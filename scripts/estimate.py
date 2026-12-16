#!/usr/bin/env python3
"""Sum size-label estimates for SSDLC issues.

stdin: JSON list from `gh issue list --state all --limit 1000 --json number,title,labels,milestone,state`
args:  --add large small ...   sizes of proposed new issues, to show the added time and new total
       --test                  run the self-check
"""
import json
import re
import sys

SIZES = {"large": 120, "medium": 60, "small": 30}  # minutes
# Work calendar: 8 h day, 5-day week, 4-week month, 12-month year.
UNITS = [("year", 12 * 4 * 5 * 8 * 60), ("month", 4 * 5 * 8 * 60), ("week", 5 * 8 * 60),
         ("day", 8 * 60), ("hour", 60), ("minute", 1)]


def fmt(minutes):
    parts = []
    for name, size in UNITS:
        n, minutes = divmod(minutes, size)
        if n:
            parts.append(f"{n} {name}{'s' if n > 1 else ''}")
    return ", ".join(parts) or "0 minutes"


def size_of(issue):
    names = {label["name"].lower() for label in issue.get("labels") or []}
    return next((s for s in SIZES if s in names), None)


def summarize(issues):
    phases, unsized = {}, []
    for issue in issues:
        size = size_of(issue)
        if not size:
            unsized.append(issue)
            continue
        prefix = re.match(r"\[([^\]]+)\]", issue.get("title") or "")
        module = (issue.get("milestone") or {}).get("title") or (prefix and prefix.group(1)) or "No module"
        row = phases.setdefault(module, {"large": 0, "medium": 0, "small": 0, "total": 0, "open": 0})
        row[size] += 1
        row["total"] += SIZES[size]
        if (issue.get("state") or "OPEN").upper() == "OPEN":
            row["open"] += SIZES[size]
    return phases, unsized


def report(issues, add):
    phases, unsized = summarize(issues)
    total = sum(r["total"] for r in phases.values())
    remaining = sum(r["open"] for r in phases.values())
    print("| Module | Large | Medium | Small | Total | Remaining |")
    print("|---|---|---|---|---|---|")
    for name in sorted(phases):
        r = phases[name]
        print(f"| {name} | {r['large']} | {r['medium']} | {r['small']} | {fmt(r['total'])} | {fmt(r['open'])} |")
    print(f"\n**Total project duration:** {fmt(total)} ({total / 60:g} h)")
    print(f"**Remaining:** {fmt(remaining)} ({remaining / 60:g} h)")
    if add:
        added = sum(SIZES[s] for s in add)
        print(f"\n**This change adds:** {fmt(added)} ({added / 60:g} h)")
        print(f"**New total:** {fmt(total + added)} ({(total + added) / 60:g} h)")
    if unsized:
        print("\nIssues with no size label (not counted):")
        for issue in unsized:
            print(f"- #{issue.get('number', '?')} {issue.get('title', '')}")
    print("\n_Work calendar: 1 day = 8 h, 1 week = 5 days, 1 month = 4 weeks, 1 year = 12 months._")


def test():
    assert fmt(0) == "0 minutes"
    assert fmt(30) == "30 minutes"
    assert fmt(150) == "2 hours, 30 minutes"
    assert fmt(480) == "1 day"
    assert fmt(2400 + 60) == "1 week, 1 hour"
    assert fmt(12 * 4 * 5 * 8 * 60 + 4 * 5 * 8 * 60) == "1 year, 1 month"
    issues = [
        {"labels": [{"name": "large"}], "milestone": {"title": "P1"}, "state": "CLOSED"},
        {"labels": [{"name": "Small"}], "milestone": None, "state": "OPEN"},
        {"title": "[Reports] Export", "labels": [{"name": "medium"}], "milestone": None},
        {"number": 9, "title": "x", "labels": []},
    ]
    phases, unsized = summarize(issues)
    assert phases["P1"]["total"] == 120 and phases["P1"]["open"] == 0
    assert phases["No module"]["open"] == 30
    assert phases["Reports"]["total"] == 60
    assert len(unsized) == 1
    print("ok")


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--test" in args:
        test()
        sys.exit()
    add = args[args.index("--add") + 1:] if "--add" in args else []
    bad = [s for s in add if s not in SIZES]
    if bad:
        sys.exit(f"Unknown size(s): {bad}. Use large, medium or small.")
    report(json.load(sys.stdin), add)
