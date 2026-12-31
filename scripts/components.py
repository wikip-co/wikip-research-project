"""Build component and handbook views from the same reviewed Git blobs."""

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path

from portal import LAT, inspect_text, render
from registry import GH, ROOT, lock, require

NAMES = sorted(set(lock) - {"content"})
MANIFEST = "docs/public-files.json"
DOCS = re.compile(r"lat\.md/[a-z][a-z0-9-]*\.md")
IMAGES = re.compile(r"docs/diagrams/[a-z][a-z0-9-]*\.png")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args])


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
    return data


def hashes(data):
    return {name: hashlib.sha256(b).hexdigest() for name, b in data.items()}


def transform(repo, name, rev, data, combined):
    """Turn code references into permalink URLs. Never package source files."""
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
        path, _, symbol = key.partition("#")
        if f"lat.md/{path}.md" in data:
            return "[[" + doc(path) + ("|" + label if label else "") + "]]"
        require(
            re.fullmatch(r"[\w./-]+", path)
            and ".." not in path
            and not path.startswith("/"),
            path,
        )
        source = git(repo, "show", rev + ":" + path).decode()
        anchor = ""
        if symbol:
            hit = re.search(
                r"(?m)^\s*(?:async )?(?:def|class) " + re.escape(symbol) + r"\b", source
            )
            require(hit, key)
            anchor = "#L" + str(source[: hit.end()].count("\n") + 1)
        return f"[{label or key}]({url}{path}{anchor})"

    for path, blob in data.items():
        if IMAGES.fullmatch(path):
            result["lat.md/assets/" + prefix + Path(path).name] = blob
            continue
        text = re.sub(r"\[\[([^\]\n]+)\]\]", reference, blob.decode())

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
