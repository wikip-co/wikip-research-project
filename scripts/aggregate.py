"""Check frozen section_batch outputs locally and emit only aggregate measurements."""

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

from registry import ROOT, read_records


def check(ok):
    if not ok:
        raise ValueError("Inconsistent batch")


def checked_items(folder, source, score, digest):
    def read(name):
        return json.loads((folder / (name + ".json")).read_bytes())

    doc, packet, receipt = map(read, ("suggestions", "packet", "verify"))
    check(receipt["ok"] is True and re.fullmatch("[0-9a-f]{64}", doc["sha256"]))
    check(doc["sha256"] == packet["archive_sha256"] == receipt["result"]["sha256"])
    check(doc["digest"] == digest(folder) and doc["doi"] == packet["doi"])
    check(doc["doi"].casefold() == source["doi"].casefold())
    check(
        score["coverage"] == packet["coverage"]
        and score["coverage"] in ("full", "abstract")
    )
    body, items = packet["body_markdown"], doc["items"]
    check(isinstance(body, str) and isinstance(items, list))
    for item in items:
        start, end = item["start"], item["end"]
        check(type(start) is type(end) is int and 0 <= start < end <= len(body))
        check(body[start:end] == item["quote"] and type(item["highlight"]) is bool)
    check(score["outcome"] == ("suggestions" if items else "empty"))
    check(
        all(
            type(score[k]) is int and score[k] >= 0
            for k in ("count", "invalid", "highlighted")
        )
    )
    check(len(items) == score["count"] and score["invalid"] == doc["rejected"])
    check(sum(i["highlight"] for i in items) == score["highlighted"])
    return items


# @lat: [[lat.md/benchmarks#Section recovery]]
def summarize(root, digest):
    raw = (root / "blind.json").read_bytes()
    sources = json.loads(raw)
    scores = (root / "scores").read_text().splitlines()
    check(isinstance(sources, list) and len(scores) == len(sources) > 0)
    check(
        len({s["doi"].strip().casefold() for s in sources if s["doi"].strip()})
        == len(sources)
    )
    totals = {
        "incoming": len(scores),
        "full": 0,
        "abstract": 0,
        "identity_review": 0,
        "unavailable": 0,
        "with_suggestions": 0,
        "empty": 0,
        "suggestions": 0,
        "highlights": 0,
        "max_highlights": 0,
        "quotes_matched": 0,
        "invalid_bindings": 0,
        "seconds": 0,
    }
    for n, (source, line) in enumerate(zip(sources, scores, strict=True)):
        row = json.loads(line)
        check(type(row["case"]) is int and row["case"] == n)
        if row["outcome"] in ("identity_review", "abstract_unavailable", "partial_source"):
            totals[
                "identity_review"
                if row["outcome"] == "identity_review"
                else "unavailable"
            ] += 1
            continue
        folder = root / "batch" / f"case{n:03d}" / "sections"
        items = checked_items(folder, source, row, digest)
        totals[row["coverage"]] += 1
        totals["with_suggestions" if items else "empty"] += 1
        totals["suggestions"] += row["count"]
        totals["quotes_matched"] += len(items)
        totals["highlights"] += row["highlighted"]
        totals["max_highlights"] = max(totals["max_highlights"], row["highlighted"])
        totals["invalid_bindings"] += row["invalid"]
        seconds = row["seconds"]
        check(type(seconds) in (int, float) and math.isfinite(seconds) and seconds >= 0)
        totals["seconds"] += seconds
    totals["seconds"] = round(totals["seconds"], 2)
    return {"input_sha256": hashlib.sha256(raw).hexdigest(), "results": totals}


def compare(batch, record):
    check(batch["input_sha256"] == record["input_sha256"])
    for key, value in batch["results"].items():
        check(record["results"][key] == value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument(
        "--compare", help="Verify against a section batch EXP identifier"
    )
    args = parser.parse_args()
    sys.path.insert(0, str(ROOT / "research-pipeline/evals"))
    try:
        from desk import digest
    except ImportError:
        parser.error(
            "Missing research-pipeline evaluation tools. Run scripts/bootstrap first."
        )
    try:
        batch = summarize(args.directory, digest)
        if args.compare:
            compare(batch, read_records()[args.compare])
        print(json.dumps(batch, indent=2, allow_nan=False))
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        OverflowError,
        IndexError,
    ):
        parser.error(
            "Batch or comparison failed. Check the input list, scores, saved sections and record locally."
        )
