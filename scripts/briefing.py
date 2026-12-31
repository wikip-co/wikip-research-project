"""Local project briefing and non-mutating readiness checks. Never source shell files."""

import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import sqlite3
import subprocess
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from http.client import HTTPConnection, HTTPException
from pathlib import Path
from string import Template

from manage import inspect
from registry import ROOT, load, lock, read_records

PROJECT = "wikip-research-project"
TOOLS = [
    "scholar-alerts",
    "scholar-scraper",
    "source-archiver",
    "study-type-classifier",
    "markdown-wiki-tools",
    "wiki-research-publisher",
    "cloudinary-uploader",
]


def command(args, cwd=ROOT):
    try:
        return subprocess.check_output(
            args,
            cwd=cwd,
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=12,
            env={**os.environ, "GIT_OPTIONAL_LOCKS": "0", "GH_PROMPT_DISABLED": "1"},
        ).strip()
    except (OSError, subprocess.SubprocessError):
        return None


def workspace(name):
    folder = ROOT if name == PROJECT else ROOT / name
    try:
        if name == PROJECT:
            head = command(["git", "rev-parse", "HEAD"])
            changes = command(["git", "status", "--porcelain"])
            if not head or changes is None:
                return {"state": "unavailable"}
            status = (head, bool(changes))
        else:
            status = inspect(name)
    except (OSError, ValueError, subprocess.SubprocessError):
        return {"state": "unexpected checkout"}
    if not status:
        return {"state": "missing"}
    head, dirty = status
    branch = command(["git", "branch", "--show-current"], folder) or "detached"
    ahead = command(
        ["git", "rev-list", "--left-right", "--count", "HEAD...@{upstream}"], folder
    )
    row = {"branch": branch, "head": head, "state": "modified" if dirty else "clean"}
    if name != PROJECT:
        row["locked"] = head == lock[name]
    if ahead:
        row["ahead"], row["behind"] = map(int, ahead.split())
    else:
        row["upstream"] = "unknown"
    return row


def github(name):
    args = [
        "gh",
        "api",
        "--paginate",
        "--slurp",
        f"repos/wikip-co/{name}/issues?state=open&per_page=100",
    ]
    # Only emit numbers. Never pass issue bodies into an agent briefing.
    raw = command(args)
    if raw is None:
        return {"state": "unavailable"}
    data = [item for page in json.loads(raw) for item in page]
    return {
        label: [row["number"] for row in data if ("pull_request" in row) == pr]
        for label, pr in (("pulls", True), ("issues", False))
    }


def config():
    values = {"HOME": str(Path.home()), "WORKSPACE_ROOT": str(ROOT)}
    path = Path(
        os.getenv(
            "RESEARCH_PIPELINE_ENV", Path.home() / ".config/research-pipeline.env"
        )
    )
    try:
        lines = path.read_text().splitlines()
    except OSError:
        lines = []
    allowed = {
        "WORKSPACE_ROOT",
        "DASH_STATE",
        "SCHOLAR_ALERTS_DB",
        "RESEARCH_POLICY_FILE",
        "RESEARCH_SKILL_FILE",
        "RESEARCH_WIKI_REPO",
        "SOURCE_ARCHIVE_DIR",
        "PROTON_DRIVE_ROOT",
        "PROTON_DRIVE_REMOTE_ROOT",
        "DASH_PORT",
    }
    for line in lines:
        k, _, v = line.removeprefix("export ").partition("=")
        if k in allowed and not any(c in v for c in ("$(", "\x60")):
            try:
                parts = shlex.split(v, comments=True)
                if len(parts) == 1:
                    values[k] = Template(parts[0]).substitute(values)
            except (ValueError, KeyError):
                pass
    values.update({k: os.environ[k] for k in allowed if k in os.environ})
    return values, path.is_file()


def database(path, queries):
    if not path.is_file():
        return {"state": "missing"}
    try:
        with closing(
            sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, timeout=1)
        ) as db:
            db.execute("PRAGMA query_only=ON")
            db.execute("PRAGMA trusted_schema=OFF")
            db.execute("BEGIN")
            return {
                key: db.execute(query).fetchone()[0] for key, query in queries.items()
            }
    except sqlite3.Error:
        return {"state": "unavailable"}


def comparisons(folder):
    tasks = folder / "tasks.json"
    path = folder / "results.db"
    if not tasks.is_file():
        return {"state": "not installed"}
    try:
        rows = json.loads(tasks.read_text())
        keys = {
            hashlib.sha256(
                json.dumps(t, sort_keys=True, ensure_ascii=False).encode()
            ).hexdigest()
            for t in rows
        }
        done = set()
        if path.is_file():
            with closing(
                sqlite3.connect(
                    path.resolve().as_uri() + "?mode=ro", uri=True, timeout=1
                )
            ) as db:
                db.execute("PRAGMA trusted_schema=OFF")
                done = {r[0] for r in db.execute("SELECT task FROM results")}
        return {
            "total": len(keys),
            "saved": len(keys & done),
            "pending": len(keys - done),
        }
    except (sqlite3.Error, OSError, ValueError, TypeError):
        return {"state": "unavailable"}


def queues(values):
    desk = Path(values.get("DASH_STATE", ROOT / "logs/control")) / "desk.db"
    alerts = Path(
        values.get("SCHOLAR_ALERTS_DB", ROOT / "scholar-alerts/data/alerts.db")
    )
    return {
        "comparisons": comparisons(desk.parent / "comparisons"),
        "alerts": database(
            alerts,
            {
                "unprocessed_selected": "SELECT count(*) FROM articles WHERE status='selected' AND processed_at IS NULL"
            },
        ),
        "desk": database(
            desk,
            {
                "jobs_active": "SELECT count(*) FROM jobs WHERE state IN ('queued','running','stopping')",
                "cards_unreviewed": "SELECT count(*) FROM cards WHERE id NOT IN (SELECT card FROM decisions)",
                "suggestions": "SELECT coalesce(sum(json_array_length(doc,'$.items')),0) FROM extracts",
                "latest_keeps": "SELECT count(*) FROM statement_edits WHERE id IN (SELECT max(id) FROM statement_edits GROUP BY card,ordinal) AND json_extract(data,'$.choice')='keep'",
                "unresolved_highlights": """SELECT count(*) FROM extracts e,json_each(e.doc,'$.items') x
                 WHERE coalesce(json_extract(x.value,'$.highlight'),1) AND coalesce((
                    SELECT json_extract(s.data,'$.choice') FROM statement_edits s
                    WHERE s.card=e.card AND s.ordinal=x.key ORDER BY s.id DESC LIMIT 1),'pending')='pending'""",
            },
        ),
    }


def probe(name, port):
    unit = command(
        [
            "systemctl",
            "--user",
            "show",
            "--value",
            "-p",
            "ActiveState",
            name + ".service",
        ]
    )
    c = HTTPConnection("127.0.0.1", port, timeout=1.2)
    result = {"unit": unit or "unknown", "port": port}
    try:
        c.request("GET", "/" if name == "research-dashboard" else "/health")
        response = c.getresponse()
        body = response.read(65536)
        result["http"] = response.status
        if name == "research-dashboard":
            result["desk_page"] = b"research" in body.lower()
        elif name == "research-llm" and response.status == 200:
            c.close()
            c.request("GET", "/v1/models")
            models = json.loads(c.getresponse().read(65536))
            result["qwen_advertised"] = any(
                "qwen" in str(m.get("id", "")).lower() for m in models.get("data", [])
            )
    except (OSError, HTTPException, ValueError, AttributeError, TypeError):
        result["probe"] = "unavailable"
    finally:
        c.close()
    return result


def doctor():
    cfg, env = config()
    port = cfg.get("DASH_PORT", "8765")
    if len(port) > 5 or not port.isdecimal() or not 0 < int(port) < 65536:
        raise ValueError("Invalid DASH_PORT")
    ports = {
        "research-dashboard": int(port),
        "research-llm": 8080,
        "clef2-backbone": 8090,
        "clef2-llm": 8091,
        "nemotron-decision": 8095,
    }
    with ThreadPoolExecutor(5) as pool:
        services = dict(zip(ports, pool.map(probe, ports, ports.values()), strict=True))
    checks = {
        key: bool(cfg.get(key)) and Path(cfg[key]).is_file()
        for key in ["RESEARCH_POLICY_FILE", "SCHOLAR_ALERTS_DB"]
    }
    checks["RESEARCH_SKILL_FILE"] = (
        Path(cfg["RESEARCH_SKILL_FILE"]).is_file()
        if cfg.get("RESEARCH_SKILL_FILE")
        else "optional"
    )
    for key in ("RESEARCH_WIKI_REPO", "SOURCE_ARCHIVE_DIR"):
        checks[key] = bool(cfg.get(key)) and Path(cfg[key]).is_dir()
    hub = Path(
        os.getenv(
            "HF_HUB_CACHE",
            Path(os.getenv("HF_HOME", Path.home() / ".cache/huggingface")) / "hub",
        )
    )
    snapshot = hub / "models--google--embeddinggemma-biomed/snapshots"
    encoder = ROOT / "research-pipeline/evals/retrieval.py"
    rev = (
        re.search(r'(?m)^REVISION = "([a-f0-9]{40})"', encoder.read_text())
        if encoder.is_file()
        else None
    )
    proton = Path.home() / "Projects/proton-sdk/cli/release/proton-drive"
    mem = (
        re.search(r"MemAvailable:\s+(\d+)", Path("/proc/meminfo").read_text())
        if Path("/proc/meminfo").exists()
        else None
    )
    return {
        "services": services,
        "files": dict(
            checks,
            environment=env,
            dashboard_python=(ROOT / "research-dashboard/.venv/bin/python").is_file(),
            embeddinggemma_cached=bool(
                rev and (snapshot / rev[1] / "model.safetensors").is_file()
            ),
        ),
        "commands": {
            k: bool(shutil.which(k))
            for k in TOOLS + ["browse", "gws", "gh", "uv", "node"]
        },
        "integration": {
            "github_auth": "unchecked",
            "proton_cli": bool(shutil.which("proton-drive"))
            or os.access(proton, os.X_OK),
            "proton_root_configured": bool(
                cfg.get("PROTON_DRIVE_ROOT") or cfg.get("PROTON_DRIVE_REMOTE_ROOT")
            ),
            "gws_local_configuration": (
                Path.home() / ".config/gws/credentials.enc"
            ).is_file(),
            "gws_and_proton_auth": "unchecked",
        },
        "resources": {
            "disk_free_mib": shutil.disk_usage(ROOT).free // 2**20,
            "memory_available_mib": int(mem[1]) // 1024 if mem else None,
        },
    }


def context(remote=False):
    plan = load("workspace/active-work.json")
    records = read_records()
    names = [PROJECT, *lock]
    brief = {
        "work": plan,
        "active_followups": {row["record"]: row["state"] for row in plan["work"]},
        "proposed_experiments": [
            k for k, r in records.items() if r["status"] == "proposed"
        ],
        "recent_records": {
            k: r["title"] for k, r in records.items() if k in plan["recent"]
        },
        "workspace": {k: workspace(k) for k in names},
    }
    if remote:
        with ThreadPoolExecutor(4) as pool:
            brief["github"] = dict(zip(names, pool.map(github, names), strict=True))
    return brief


def main(kind):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--private", action="store_true", help="Include local read-only queue counts"
    )
    parser.add_argument(
        "--github",
        action="store_true",
        help="Query GitHub for open work or authenticated account access",
    )
    args = parser.parse_args()
    if kind == "doctor":
        report = doctor()
        if args.github:
            report["integration"]["github_auth"] = (
                command(["gh", "api", "user", "--silent"]) is not None
            )
    else:
        report = context(args.github)
    if args.private:
        report["queues"] = queues(config()[0])
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(
            "Git distances use cached upstream refs. Optional services may be stopped."
        )
        for key, value in report.items():
            print("\n" + key.upper().replace("_", " "))
            if isinstance(value, dict):
                for name, info in value.items():
                    print(" ", name, json.dumps(info, ensure_ascii=False))
            else:
                print(*value)
