#!/usr/bin/env python3
"""Local checkout, revision and search commands. No user service management."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from portal import LAT
from registry import ROOT, lock, repos, require


def git(d, *args):
    return subprocess.check_output(["git", "-C", d, *args], text=True).strip()


def inspect(r):
    d = ROOT / r
    if not (d / ".git").exists():
        return None
    require(not d.is_symlink() and Path(git(d, "rev-parse", "--show-toplevel")) == d, r)
    remote = git(d, "remote", "get-url", "origin").removesuffix(".git")
    require(
        remote in (f"git@github.com:wikip-co/{r}", f"https://github.com/wikip-co/{r}"),
        f"Unexpected remote for {r}",
    )
    return git(d, "rev-parse", "HEAD"), bool(git(d, "status", "--porcelain"))


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument(
        "command",
        choices=["bootstrap", "status", "snapshot", "search", "check-components"],
    )
    cli.add_argument("query", nargs="?")
    cli.add_argument("--repo", choices=list(repos))
    cli.add_argument("--all", action="store_true")
    args = cli.parse_args()
    if args.command == "search":
        if not args.query:
            cli.error("Specify a quoted query")
        if args.repo and args.all:
            cli.error("Choose one scope")
        names = (
            [args.repo] if args.repo else (["."] + list(repos) if args.all else ["."])
        )
        for name in names:
            d = ROOT / name
            if name != "." and (
                not inspect(name) or not (d / "lat.md/lat.md").exists()
            ):
                print(f"{name}: no local graph", file=sys.stderr)
                continue
            print("##", d.name, flush=True)
            subprocess.run(
                [LAT, "search", "--limit", "3", "--", args.query], cwd=d, check=True
            )
        return
    frozen = {}
    for r, h in lock.items():
        d = ROOT / r
        if args.command == "bootstrap" and not d.exists():
            subprocess.run(
                [
                    "git",
                    "clone",
                    "--no-checkout",
                    f"https://github.com/wikip-co/{r}.git",
                    d,
                ],
                check=True,
            )
            subprocess.run(["git", "-C", d, "checkout", "--detach", h], check=True)
        status = inspect(r)
        if not status:
            require(
                args.command not in ("snapshot", "check-components"), f"Missing {r}"
            )
            print(f"{r:26} missing or occupied")
            continue
        rev, dirty = status
        if args.command == "snapshot":
            require(not dirty, f"Uncommitted work in {r}")
            frozen[r] = rev
        elif args.command == "check-components":
            if r != "content":
                subprocess.run([LAT, "check"], cwd=d, check=True)
        else:
            print(
                f"{r:26} {rev[:12]}",
                "modified" if dirty else "clean",
                "locked" if h == rev else "different revision",
            )
    if frozen:
        print(json.dumps(frozen, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
