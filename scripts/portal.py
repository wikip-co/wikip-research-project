"""Stage only reviewed, tracked public documentation in a fresh directory."""

import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlencode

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


def inspect_source(s, label):
    # Public code uses loopback defaults, a synthetic URL test and shell
    # placeholders. Keep the stricter prose policy for all other inputs.
    for literal in (
        "http://127.0.0.1",
        "https://127.0.0.1",
        "https://10.0.0.1:443/test",
        "~/.config/research-pipeline.env",
        "~/.local/bin/research-test",
        "/Tools/freehand/home/skills",
    ):
        s = s.replace(literal, "")
    require("\0" not in s, label)
    require(not PRIVATE.search(s), f"Private reference in {label}")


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
                r"(?:(?:README|SECURITY|AGENTS|CONTRIBUTING|STATUS|HANDOFF|ROADMAP)\.md|package(?:-lock)?\.json|\.gitignore|"
                r"(?:\.github|lat\.md|scripts|tests|diagrams)/.+|"
                r"workspace/(?:active-work|public-files|repositories|revisions\.lock)\.json|records/(?:ADR|EXP)-[0-9]{4}\.json)",
                key,
            ),
            "Unapproved workspace path",
        )
        if key.startswith(("records/", "workspace/")):
            inspect_text((ROOT / key).read_text(), key)


HANDBOOK_SOURCES = ("scripts/registry.py", "scripts/aggregate.py")


def inventory():
    files = {}
    for key in [*tracked(), *HANDBOOK_SOURCES]:
        p = ROOT / key
        require(
            key in HANDBOOK_SOURCES
            or re.fullmatch(r"lat\.md/(?:[a-z0-9_-]+/)?[a-z0-9_-]+\.(md|png)", key),
            key,
        )
        require(p.is_file() and p.resolve() == p, f"Invalid file or symlink {key}")
        if key in HANDBOOK_SOURCES:
            require(
                subprocess.check_output(["git", "show", ":" + key], cwd=ROOT)
                == p.read_bytes(),
                "Stage reviewed " + key,
            )
            inspect_source(p.read_text(), key)
        elif p.suffix == ".md":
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
    from components import stage_sources

    stage_sources(tmp, files)
    return files


def work(build=False):
    check_workspace()
    with tempfile.TemporaryDirectory() as private:
        tmp = Path(private)
        files = stage(tmp)
        subprocess.run([LAT, "check"], cwd=tmp, check=True)
        if not build:
            return
        render(tmp, files, BASE, "Wikip Research")


def complete_graph(site, manifest, graph):
    """Lat 0.13 exports shell and text views but omits their graph edges."""
    nodes = {node["id"]: node for node in graph["nodes"]}
    changed = False
    for key in manifest["sources"]:
        path, symbol, section, line, _ = json.loads(key)
        if symbol or not section or Path(path).suffix not in ("", ".sh", ".txt"):
            continue
        doc = section.split("#", 1)[0].removeprefix("lat.md/") + ".md"
        src = "document:" + doc
        dst = "source:" + path
        edge = f"edge:source:{src}->{dst}"
        if any(e["id"] == edge for e in graph["edges"]):
            continue
        if dst not in nodes:
            url = f"/{site.name}/@ui/code/{path}/?" + urlencode(
                {"from": section, "line": line}
            )
            nodes[dst] = {
                "id": dst,
                "kind": "source",
                "label": Path(path).name,
                "sourcePath": path,
                "url": url,
                "breadcrumbs": path.split("/"),
                "inDegree": 0,
                "outDegree": 0,
            }
            graph["nodes"].append(nodes[dst])
        nodes[dst]["inDegree"] += 1
        nodes[src]["outDegree"] += 1
        graph["edges"].append(
            {"id": edge, "from": src, "to": dst, "kind": "source", "weight": 1}
        )
        changed = True
    if changed:
        old = site / manifest["graph"]
        payload = json.dumps(graph, ensure_ascii=False, separators=(",", ":")).encode()
        name = hashlib.sha256(payload).hexdigest()[:20] + ".json"
        old.write_bytes(payload)
        old.rename(old.with_name(name))
        manifest["graph"] = str(Path(manifest["graph"]).with_name(name))
        (site / "@ui/data/manifest.json").write_text(json.dumps(manifest))
        sync_bootstrap(site, manifest, graph)


def sync_bootstrap(site, manifest, graph):
    """Keep initial HTML and later graph navigation on the same Lat data."""
    tag = '<script id="lat-static-bootstrap" type="application/json">'
    for page in site.rglob("*.html"):
        before, marker, rest = page.read_text().partition(tag)
        if not marker:
            continue
        body, end, after = rest.partition("</script>")
        require(end, "Invalid Lat bootstrap")
        initial = json.loads(body)
        initial["manifest"] = manifest
        if "/@ui/api/graph" in initial["responses"]:
            initial["responses"]["/@ui/api/graph"] = graph
        payload = json.dumps(initial, separators=(",", ":")).replace("<", r"\u003c")
        page.write_text(before + marker + payload + end + after)


def verify_sources(site, files):
    expected = {k: v for k, v in files.items() if not k.startswith("lat.md/")}
    data = site / "@ui/data"
    actual = {}
    for f in (data / "source-files").glob("*.json"):
        item = json.loads(f.read_text())
        path = item["path"]
        require(path not in actual, "Duplicate source")
        actual[path] = hashlib.sha256(item["content"].encode()).hexdigest()
    require(
        actual == expected,
        "Unreviewed, changed or missing source files: "
        + str(
            sorted(
                k
                for k in actual.keys() | expected.keys()
                if actual.get(k) != expected.get(k)
            )
        ),
    )
    manifest = json.loads((data / "manifest.json").read_text())
    graph = json.loads((site / manifest["graph"]).read_text())
    complete_graph(site, manifest, graph)
    graph_page = site / "@ui/graph/index.html"
    page = graph_page.read_text()
    body = page.split('id="lat-static-bootstrap" type="application/json">', 1)[1].split(
        "</script>", 1
    )[0]
    initial = json.loads(body)
    require(
        initial["manifest"] == manifest
        and initial["responses"]["/@ui/api/graph"] == graph,
        "Lat HTML and graph export disagree",
    )
    # Lat replaces a direct graph URL with "/" when no target is supplied.
    # Give it the Pages base path so refresh stays within this repository.
    default_target = """<script>
    {
      const url = new URL(location.href);
      if (!url.searchParams.get("target")) {
        url.searchParams.set("target", new URL("../../", url).pathname);
        history.replaceState(history.state, "", url);
      }
    }
    </script>"""
    require("</head>" in page, "Missing graph shell")
    graph_page.write_text(page.replace("</head>", default_target + "\n  </head>", 1))
    nodes = [n for n in graph["nodes"] if n["kind"] == "source"]
    require(
        {n["sourcePath"] for n in nodes} == set(expected), "Incorrect graph sources"
    )
    require(not manifest["externals"], "Unexpected external source")
    require(not (data / "external-source-files").exists(), "External files in export")
    routes = set()
    for key, route in manifest["sources"].items():
        path, symbol, *_ = json.loads(key)
        routes.add((path, symbol))
        require(path in expected, "Unapproved source route")
        require((site / route["view"]).is_file(), "Missing source view")
        require(json.loads((site / route["file"]).read_text())["path"] == path, path)

    for n in nodes:
        path = n["sourcePath"]
        require((path, n.get("symbol", "")) in routes, "Missing graph route")
        require(
            (site / "@ui/code" / path / "index.html").is_file(), "Missing source page"
        )


def render(tmp, files, base, logo):
    subprocess.run(
        [
            LAT,
            "ui",
            "build",
            "static",
            "out",
            "--base",
            f"/{base}/",
            "--logo-text",
            logo,
        ],
        cwd=tmp,
        check=True,
    )
    site = tmp / "out" / base
    require(f"/{base}/@ui/" in (site / "index.html").read_text(), "wrong public prefix")
    for f in site.rglob("*"):
        require(not f.is_symlink(), f)
        if f.is_file() and f.suffix in (".md", ".html", ".json"):
            if f.parent.name in ("source-files", "source-views"):
                inspect_source(f.read_text(), f)
            else:
                inspect_text(f.read_text(), f)
    verify_sources(site, files)
    originals = {
        str(Path(k).relative_to("lat.md"))
        for k in files
        if k.startswith("lat.md/") and k.endswith(".md")
    }
    require(
        {str(p.relative_to(site)) for p in site.rglob("*.md")} == originals,
        "Unexpected documents",
    )
    for k, h in files.items():
        if k.endswith(".png"):
            published = site / "@ui/resources" / Path(k).relative_to("lat.md")
            require(hashlib.sha256(published.read_bytes()).hexdigest() == h, k)
    dest = ROOT / ".lat-build" / base
    require(dest.parent.resolve() == dest.parent, "Invalid output directory")
    if dest.exists():
        require(
            not dest.is_symlink() and (dest / "@ui/data/manifest.json").is_file(),
            "Unexpected output directory",
        )
        shutil.rmtree(dest)
    shutil.copytree(site, dest)
    print("Verified static build at", dest)
