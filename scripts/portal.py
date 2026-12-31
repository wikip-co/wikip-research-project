"""Stage only reviewed, tracked public documentation in a fresh directory."""

import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from registry import ROOT, generate, require

BASE = "wikip-research-project"
LAT = ROOT / "node_modules/.bin/lat"
MANIFEST = ROOT / "workspace/public-files.json"
PRIVATE = re.compile(
    r"(?i)(?:/home/|~/|agent\.wikip\.co|vault\.wikip\.co|https?://(?:localhost|127\.|10\.|192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.)|-----BEGIN [A-Z ]*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_|Bearer [A-Za-z0-9_=-]{16,})"
)


def tracked():
    return (
        subprocess.check_output(["git", "ls-files", "-z", "--", "lat.md"], cwd=ROOT)
        .decode()
        .rstrip("\0")
        .split("\0")
    )


def inspect_text(s, label):
    require(not PRIVATE.search(s), f"Private reference in {label}")
    require("{%" not in s, f"Unconverted template tag in {label}")


def check_workspace():
    # Guard the public Git tree too. The working directory holds private runs
    # and independent Git checkouts alongside the handbook.
    entries = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=ROOT)
    for entry in entries.decode().rstrip("\0").split("\0"):
        meta, key = entry.split("\t", 1)
        mode, _, stage = meta.split()
        require(
            mode in ("100644", "100755") and stage == "0",
            "Non-regular or conflicted Git entry",
        )
        require(
            re.fullmatch(
                r"(?:(?:README|SECURITY|AGENTS|CONTRIBUTING)\.md|package(?:-lock)?\.json|\.gitignore|"
                r"(?:\.github|lat\.md|scripts|tests|diagrams)/.+|"
                r"workspace/(?:public-files|repositories|revisions\.lock)\.json|records/(?:ADR|EXP)-[0-9]{4}\.json)",
                key,
            ),
            "Unapproved workspace path",
        )
        if key.startswith(("records/", "workspace/")):
            inspect_text((ROOT / key).read_text(), key)


def inventory():
    files = {}
    for key in tracked():
        p = ROOT / key
        require(
            re.fullmatch(r"lat\.md/(?:[a-z0-9_-]+/)?[a-z0-9_-]+\.(md|png)", key), key
        )
        require(p.is_file() and p.resolve() == p, f"Invalid file or symlink {key}")
        if p.suffix == ".md":
            inspect_text(p.read_text(), key)
        else:
            require(p.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), key)
        files[key] = hashlib.sha256(p.read_bytes()).hexdigest()
    return files


def refresh():
    MANIFEST.write_text(json.dumps(inventory(), indent=2, sort_keys=True) + "\n")


def stage(tmp):
    generate()
    files = inventory()
    require(
        files == json.loads(MANIFEST.read_text()),
        "Check staged changes then run scripts/validate --refresh",
    )
    for key, sha in files.items():
        dst = tmp / key
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / key, dst)
        require(hashlib.sha256(dst.read_bytes()).hexdigest() == sha, key)
    return files


def work(build=False):
    check_workspace()
    with tempfile.TemporaryDirectory() as private:
        tmp = Path(private)
        files = stage(tmp)
        subprocess.run([LAT, "check"], cwd=tmp, check=True)
        if not build:
            return
        subprocess.run(
            [
                LAT,
                "ui",
                "build",
                "static",
                "out",
                "--base",
                f"/{BASE}/",
                "--logo-text",
                "Wikip Research",
            ],
            cwd=tmp,
            check=True,
        )
        site = tmp / "out" / BASE
        require(
            f"/{BASE}/@ui/" in (site / "index.html").read_text(), "wrong public prefix"
        )
        for f in site.rglob("*"):
            require(not f.is_symlink(), f)
            if f.is_file() and f.suffix in (".md", ".html", ".json"):
                inspect_text(f.read_text(), f)
        require(not (site / "@ui/data/source-files").exists(), "source files in export")
        originals = {
            str(Path(k).relative_to("lat.md")) for k in files if k.endswith(".md")
        }
        require(
            {str(p.relative_to(site)) for p in site.rglob("*.md")} == originals,
            "Unexpected documents",
        )
        for k, h in files.items():
            if k.endswith(".png"):
                published = site / "@ui/resources" / Path(k).relative_to("lat.md")
                require(hashlib.sha256(published.read_bytes()).hexdigest() == h, k)
        dest = ROOT / ".lat-build" / BASE
        require(dest.parent.resolve() == dest.parent, "Invalid output directory")
        if dest.exists():
            require(
                not dest.is_symlink() and (dest / "@ui/data/manifest.json").is_file(),
                "Unexpected output directory",
            )
            shutil.rmtree(dest)
        shutil.copytree(site, dest)
        print("Verified static build at", dest)
