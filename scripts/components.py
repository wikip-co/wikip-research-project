"""Build component and handbook views from the same reviewed Git blobs."""

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from portal import LAT, inspect_source, inspect_text, render
from registry import GH, ROOT, lock, require

NAMES = sorted(set(lock) - {"content"})
MANIFEST = "docs/public-files.json"
DOCS = re.compile(r"lat\.md/[a-z][a-z0-9-]*\.md")
IMAGES = re.compile(r"docs/diagrams/[a-z][a-z0-9-]*\.png")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args])


SOURCE = re.compile(
    r"(?:(?:[a-zA-Z0-9_-]+/)*[a-zA-Z0-9_-]+\.(?:py|sh|js)|"
    r"bin/research-(?:autopilot|test)|launch|scripts/(?:build-site|prepare-content)|"
    r"site-content-excludes\.txt|skills/research-pipeline/SKILL\.md)"
)
SKILL = "skills/research-pipeline/SKILL.md"
LINK = re.compile(r"\[\[([^\]\n]+)\]\]")


def files(repo, rev):
    data = {}
    for line in (
        git(repo, "ls-tree", "-rz", rev, "--", "lat.md", "docs/diagrams")
        .decode()
        .split("\0")
    ):
        if not line:
            continue
        meta, name = line.split("\t", 1)
        if not DOCS.fullmatch(name) and not IMAGES.fullmatch(name):
            require(
                not name.startswith("lat.md/") and name != MANIFEST,
                "Unexpected Lat file",
            )
            continue
        require(meta.startswith("100644 blob "), name)
        blob = git(repo, "show", f"{rev}:{name}")
        if DOCS.fullmatch(name):
            inspect_text(blob.decode(), name)
        else:
            require(blob.startswith(b"\x89PNG\r\n\x1a\n"), name)
        data[name] = blob
    require(
        "lat.md/lat.md" in data and "docs/diagrams/architecture.png" in data,
        "Missing guide",
    )
    # A symbol link exposes its entire file. Review and pin the full bytes.
    paths = {
        target.split("|", 1)[0].split("#", 1)[0]
        for key, blob in data.items()
        if DOCS.fullmatch(key)
        for target in LINK.findall(blob.decode())
    }
    for path in sorted(paths):
        if f"lat.md/{path}.md" in data:
            continue
        require(SOURCE.fullmatch(path), f"Unapproved source path {path}")
        entry = git(repo, "ls-tree", "-z", rev, "--", path)
        require(entry.startswith((b"100644 blob ", b"100755 blob ")), path)
        blob = git(repo, "show", rev + ":" + path)
        inspect_source(blob.decode(), path)
        data[path] = blob
    return data


def hashes(data):
    return {name: hashlib.sha256(b).hexdigest() for name, b in data.items()}


def transform(repo, name, rev, data, combined):
    """Keep native Lat references, qualifying files in the combined workspace."""
    slug = name.replace(".", "-")
    prefix = slug + "-" if combined else ""
    base = "components/" if combined else ""
    url = f"{GH}{name}/blob/{rev}/"
    result = {}

    def doc(key):
        if key == "lat":
            return slug if combined else "lat"
        return prefix + key

    def reference(m):
        key, _, label = m[1].partition("|")
        path, _, _symbol = key.partition("#")
        if f"lat.md/{path}.md" in data:
            return "[[" + doc(path) + ("|" + label if label else "") + "]]"
        require(SOURCE.fullmatch(path) and path in data, key)
        if path == SKILL:
            return f"[[{doc('playbook')}|{label or path}]]"
        return "[[" + (name + "/" if combined else "") + m[1] + "]]"

    for path, blob in data.items():
        if IMAGES.fullmatch(path):
            result["lat.md/assets/" + prefix + Path(path).name] = blob
            continue
        if path == SKILL:
            # Lat excludes external skill Markdown from the code viewer.
            # Present this reviewed guide as a document and pin its references.
            text = blob.decode().split("---\n", 2)[-1].lstrip()
            text = re.sub(
                r"^(# .+)$",
                r"\1\n\nFollow a paper from intake to a proposed article change.",
                text,
                count=1,
                flags=re.MULTILINE,
            )
            text = re.sub(
                r"^(### 1\. .+)\n```",
                r"\1\n\nInspect pending alerts before selecting a paper.\n\n```",
                text,
                flags=re.MULTILINE,
            )
            text = text.replace(
                "](references/", f"]({url}{Path(path).parent}/references/"
            )
            inspect_text(text, path)
            result["lat.md/" + base + doc("playbook") + ".md"] = (
                text + f"\n[Original playbook]({url}{path})\n"
            ).encode()
            continue
        if SOURCE.fullmatch(path):
            if combined:
                # Keep line numbers intact and point the source annotation
                # back at the component's operation page in the integrated graph.
                blob = blob.replace(
                    b"@lat: [[lat.md/operation#",
                    f"@lat: [[lat.md/components/{slug}-operation#".encode(),
                )
            result[(name + "/" if combined else "") + path] = blob
            continue
        require(DOCS.fullmatch(path), path)
        text = LINK.sub(reference, blob.decode())
        if path == "lat.md/lat.md" and SKILL in data and not combined:
            text += "\n- [[playbook]] — Research workflow and individual commands.\n"

        def image(m):
            require("docs/diagrams/" + m[2] in data, m[2])
            return (
                f"![{m[1]}](" + ("../" if combined else "") + f"assets/{prefix}{m[2]})"
            )

        text = re.sub(r"!\[([^\]]*)\]\(\.\./docs/diagrams/([\w-]+\.png)\)", image, text)
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text):
            require(
                target.startswith("https://")
                or re.fullmatch(r"(?:\.\./)?assets/[a-z0-9-]+\.png", target),
                "Unapproved link",
            )
        text = text.replace(f"{GH}{name}/tree/main/", f"{GH}{name}/tree/{rev}/")
        text += f"\n[Source at {rev[:10]}]({url}{path}) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)\n"
        result["lat.md/" + base + doc(Path(path).stem) + ".md"] = text.encode()
    return result


def collect(repo, name, rev, combined):
    data = files(repo, rev)
    require(
        hashes(data) == json.loads(git(repo, "show", rev + ":" + MANIFEST)),
        "Review and refresh " + name + " manifest",
    )
    return transform(repo, name, rev, data, combined)


def locked_guide(name):
    """Read the locked tree, even when the active checkout has moved on."""
    repo = ROOT / name
    rev = lock[name]
    if (repo / ".git").exists():
        require(repo.resolve() == repo, name)
        return collect(repo, name, rev, True)
    # Fresh handbook clones and CI have no siblings. Fetch only the public
    # commit in a disposable repository, without a checkout or execution.
    with tempfile.TemporaryDirectory() as d:
        git(d, "init", "--bare", "--quiet")
        git(d, "fetch", "--quiet", "--no-tags", "--depth=1", GH + name + ".git", rev)
        return collect(d, name, rev, True)


def stage_sources(tmp, files):
    with ThreadPoolExecutor(max_workers=4) as pool:
        for result in pool.map(locked_guide, NAMES):
            for key, blob in result.items():
                if key.startswith("lat.md/"):
                    require(
                        files.get(key) == hashlib.sha256(blob).hexdigest(),
                        f"Guide differs from locked component: {key}",
                    )
                else:
                    require(key not in files, "Source path collision")
                    write(tmp, {key: blob})
                    files[key] = hashlib.sha256(blob).hexdigest()


def write(folder, data):
    for key, blob in data.items():
        p = folder / key
        require(p.resolve() == p, "Unexpected symlink")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(blob)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["manifest", "build", "assemble", "verify"])
    p.add_argument("name", nargs="?", choices=NAMES)
    p.add_argument("--checkout", type=Path)
    args = p.parse_args()
    if args.mode in {"assemble", "verify"}:
        expected = set()
        for name in NAMES:
            result = collect(ROOT / name, name, lock[name], True)
            result = {k: v for k, v in result.items() if k.startswith("lat.md/")}
            require(expected.isdisjoint(result), "Component output collision")
            expected.update(result)
            if args.mode == "assemble":
                write(ROOT, result)
            else:
                require(
                    all((ROOT / k).read_bytes() == v for k, v in result.items()), name
                )
        if args.mode == "verify":
            managed = {
                str(f.relative_to(ROOT))
                for f in (ROOT / "lat.md/components").glob("*.md")
                if f.name != "components.md"
            }
            managed.update(
                str(f.relative_to(ROOT))
                for name in NAMES
                for f in (ROOT / "lat.md/assets").glob(
                    name.replace(".", "-") + "-*.png"
                )
            )
            require(
                managed == expected,
                "Unexpected component outputs. Review retired pages and diagrams.",
            )
        return
    if not args.name:
        p.error("Select a repository")
    repo = (args.checkout or ROOT / args.name).resolve()
    if args.mode == "manifest":
        tree = git(repo, "write-tree").decode().strip()
        write(
            repo,
            {
                MANIFEST: (
                    json.dumps(hashes(files(repo, tree)), indent=2, sort_keys=True)
                    + "\n"
                ).encode()
            },
        )
        return
    rev = git(repo, "rev-parse", "HEAD").decode().strip()
    result = collect(repo, args.name, rev, False)
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        write(tmp, result)
        subprocess.run([LAT, "check"], cwd=tmp, check=True)
        render(tmp, hashes(result), args.name, args.name)


if __name__ == "__main__":
    main()
