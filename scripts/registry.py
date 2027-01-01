"""Validate the public ledger and derive readable, cross-linked Lat pages."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "lat.md"
GH = "https://github.com/wikip-co/"
HOME = GH + "wikip-research-project/blob/main/"


def load(path):
    return json.loads((ROOT / path).read_text())


repos = load("workspace/repositories.json")
lock = load("workspace/revisions.lock.json")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_records():
    records = {}
    require(
        set(repos) == set(lock) and len(lock) == 13,
        "workspace manifest and lock disagree",
    )
    for r, h in lock.items():
        require(
            re.fullmatch(r"[a-z][a-z0-9.-]+", r)
            and ".." not in r
            and re.fullmatch("[0-9a-f]{40}", h),
            r,
        )
    for f in sorted((ROOT / "records").glob("*.json")):
        r = json.loads(f.read_text())
        k = f.stem
        require(
            re.fullmatch("(EXP|ADR)-[0-9]{4}", k) and r["id"] == k,
            f"invalid record {k}",
        )
        fields = {"id", "date", "title", "status"}
        if k.startswith("ADR"):
            fields.update(
                ("decision", "tradeoff", "revisit", "components", "experiments")
            )
        else:
            fields.update(
                (
                    "question",
                    "method",
                    "models",
                    "input_sha256",
                    "revisions",
                    "results",
                    "interpretation",
                    "limitations",
                )
            )
        require(r.keys() == fields, f"Unexpected or missing fields in {k}")
        import datetime

        datetime.date.fromisoformat(r["date"])
        require(r["title"].strip(), k)
        if k.startswith("ADR"):
            require(
                r["status"] in ("proposed", "accepted", "superseded", "rejected"), k
            )
            require(
                set(r["components"]) <= repos.keys()
                and all(r[i] for i in ("decision", "tradeoff", "revisit")),
                k,
            )
        else:
            require(
                r["status"] in ("completed", "proposed", "preliminary", "inconclusive"),
                k,
            )
            require(
                all(
                    r[x]
                    for x in (
                        "question",
                        "method",
                        "interpretation",
                        "limitations",
                        "models",
                    )
                ),
                k,
            )
            require(
                r["input_sha256"] is None
                or re.fullmatch("[a-f0-9]{64}", r["input_sha256"]),
                k,
            )
            for role, h in r["revisions"].items():
                require(
                    role.split("/")[0] in lock and re.fullmatch("[0-9a-f]{40}", h), role
                )
            m = r["results"]
            require(isinstance(m, dict) and bool(m) == (r["status"] != "proposed"), k)
            for key, value in m.items():
                require(
                    re.fullmatch("[a-z][a-z0-9_]+", key)
                    and type(value) in (float, int)
                    and 0 <= value < float("inf"),
                    k,
                )
            if "incoming" in m:
                require(
                    m["incoming"]
                    == sum(
                        m[i]
                        for i in ["full", "abstract", "identity_review", "unavailable"]
                    ),
                    k,
                )
                require(
                    m["with_suggestions"] + m["empty"] == m["full"] + m["abstract"], k
                )
                require(
                    m["quotes_matched"] <= m["suggestions"]
                    and m["highlights"] <= m["suggestions"],
                    k,
                )
        records[k] = r
    for k, r in records.items():
        for ref in r.get("experiments", []):
            require(
                ref in records and ref.startswith("EXP-"),
                f"{k} references missing {ref}",
            )
    return records


def ref(k):
    return ("decisions/" if k.startswith("ADR") else "experiments/") + k.lower()


def links(keys):
    return " · ".join(f"[[{ref(k)}|{k}]]" for k in keys)


# @lat: [[lat.md/lat#Find your way]]
def pages():
    records = read_records()
    out = {}
    for kind, prefix, about in [
        (
            "decisions",
            "ADR",
            "Find the engineering rule, its cost and the evidence that would warrant changing it. Dates record when decisions entered this register.",
        ),
        (
            "experiments",
            "EXP",
            "Frozen first passes, paired diagnostics and proposed protocols have different denominators. Follow each record to its observations and limitations.",
        ),
    ]:
        index = [f"# {kind.title()}", about]
        for k, r in records.items():
            if not k.startswith(prefix):
                continue
            title = r["title"]
            status = r["status"]
            index.append(f"- [[{k.lower()}|{k} · {title}]] — {status.capitalize()}")
            body = [
                f"# {k} · {title}",
                f"**{status.capitalize()}** · {r['date']} · [Record JSON]({HOME}records/{k}.json)",
            ]
            if prefix == "ADR":
                body += [
                    "## Decision",
                    r["decision"],
                    "## Alternatives and consequences",
                    r["tradeoff"],
                    "## Reconsideration",
                    r["revisit"],
                ]
                if r["experiments"]:
                    body += [
                        "## Evidence",
                        "Read the linked trials and protocols.",
                        " ".join([links(r["experiments"])]),
                    ]
                body += [
                    "## Ownership",
                    "Review these components when changing this decision.",
                    " · ".join(f"[{x}]({GH}{x})" for x in r["components"]),
                ]
            else:
                body += [
                    "## Question",
                    r["question"],
                    "## Method",
                    r["method"],
                    "Models or retrieval methods — " + r["models"],
                ]
                if r["results"]:
                    table = ["| Measure | Value |", "| --- | ---: |"]
                    table.extend(
                        f"| {name.replace('_', ' ')} | {val:,} |"
                        for name, val in r["results"].items()
                    )
                    body += [
                        "## Measurements",
                        "Values are aggregates for this run.",
                        "\n".join(table),
                    ]
                body += [
                    "## "
                    + (
                        "Acceptance criteria"
                        if status == "proposed"
                        else "Interpretation"
                    ),
                    r["interpretation"],
                    "## Limits",
                    r["limitations"],
                ]
                if status != "proposed":
                    body += [
                        "## Provenance",
                        "Only recovered revision identifiers and input hashes are recorded. The current workspace lock describes a different snapshot.",
                    ]
                    if r["input_sha256"]:
                        body += [f"Private manifest SHA-256 `{r['input_sha256']}`"]
                    for role, h in r["revisions"].items():
                        body += [
                            f"[{role} at {h[:10]}]({GH}{role.split('/')[0]}/tree/{h})"
                        ]
                    if not r["revisions"]:
                        body += [
                            "No complete code revision was recovered for this record."
                        ]
                decisions = [
                    i for i, row in records.items() if k in row.get("experiments", [])
                ]
                if decisions:
                    body += [
                        "## Related decisions",
                        "Trace how this evidence informs the system.",
                        links(decisions),
                    ]
            out[ref(k) + ".md"] = "\n\n".join(body) + "\n"
        out[f"{kind}/{kind}.md"] = (
            "\n\n".join(index[:2]) + "\n\n" + "\n".join(index[2:]) + "\n"
        )
    directory = [
        "# Component directory",
        "Follow an entry point at the locked revision. Each gallery describes local commands, behavior and tests. Use [[architecture|system maps]] to trace handoffs.",
    ]
    index = [
        "# Component guides",
        "Read a locked guide here or open the latest standalone site. Each snapshot links to its exact Git revision. The content repository stays in the [[repositories|component directory]].",
    ]
    for name, r in repos.items():
        url = GH + name + "/tree/" + lock[name] + "/"
        gallery = ".github" if name == "content" else "docs"
        entry = r["entry"].split("#")[0]
        implementation = (
            f"[[{name}/{r['entry']}|{r['role']} entry]]"
            if name != "content"
            else f"[{r['role']} entry]({GH}{name}/blob/{lock[name]}/{entry})"
        )
        directory += [
            f"## {name}",
            r["summary"],
            r["rule"],
            r["check"],
            f"{implementation} · [Diagrams]({url}{gallery}/diagrams) · [Latest source]({GH}{name})",
        ]
        if name != "content":
            slug = name.replace(".", "-")
            directory.append(
                f"[[components/{slug}|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/{name}/)"
            )
            group = [
                f"## {name}",
                r["summary"],
                f"- [[{slug}|Overview]] — Responsibilities and source entry point.",
                f"- [[{slug}-operation|Operation]] — Handoffs and troubleshooting.",
                f"- [[{slug}-diagrams|Diagrams]] — Architecture, commands and states.",
            ]
            if name == "research-skills":
                group.append(
                    "- [[research-skills-playbook|Playbook]] — Follow the tool sequence."
                )
            if name == "research-pipeline":
                group.append(
                    "- [[research-pipeline-statements|Statements]] — Extraction and ranking."
                )
            index += group[:2] + ["\n".join(group[2:])]
    out["components/components.md"] = "\n\n".join(index) + "\n"
    out["repositories.md"] = "\n\n".join(directory) + "\n"
    work = load("workspace/active-work.json")
    require(all(k in records for k in work["recent"]), "Unknown recent record")
    require(
        all((ROOT / p).is_file() for p in work["entry_points"]),
        "Unknown handoff document",
    )
    status = [
        "# Current engineering work",
        work["phase"] + " · " + work["as_of"],
        "## Next actions",
        "These priorities reflect recorded evidence. Check the live desk before assuming a review is still pending.",
    ]
    for item in work["work"]:
        key = item["record"]
        require(
            key in records and set(item["owners"]) <= lock.keys(),
            "Invalid work reference",
        )
        status.extend(
            [
                f"### {records[key]['title']}",
                f"[[{ref(key)}|{key}]] · {item['state']}.",
                item["next"],
                "Owners include " + ", ".join(item["owners"]) + ".",
            ]
        )
    status += [
        "## Known limits",
        "Review these before interpreting a result.",
        "\n".join("- " + x for x in work["issues"]),
        "## Recent decisions and experiments",
        "These records explain the current priorities.",
        links(work["recent"]),
    ]
    out["status.md"] = "\n\n".join(status) + "\n"
    return out


def generate(write=False):
    result = pages()
    for f, body in result.items():
        path = DOC / f
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body)
        else:
            require(
                path.exists() and path.read_text() == body,
                f"Stale {f}. Run python3 scripts/registry.py --write",
            )
    for kind in ("experiments", "decisions"):
        for path in (DOC / kind).rglob("*.md"):
            require(str(path.relative_to(DOC)) in result, f"unmanaged {path}")
    print("Verified", len(result), "registry and directory pages")


if __name__ == "__main__":
    generate(sys.argv[1:] == ["--write"])
