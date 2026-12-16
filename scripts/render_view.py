#!/usr/bin/env python3
"""Render docs/requirements-traceability.md (+ optional GitHub issues) as one HTML page.

usage: render_view.py <traceability.md> <out.html> [--issues issues.json] [--title "Project"]
       render_view.py --test
issues.json: output of `gh issue list --state all --limit 1000 --json number,title,labels,milestone,state`
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estimate import fmt, summarize  # noqa: E402

STATUS = {"yes": "ok", "partial": "warn", "no": "bad"}


def parse_tables(text):
    """Return {first header cell lower: (header, rows)} for every markdown table."""
    tables, current = {}, None
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            current = None
            continue
        # shortcut: a "|" inside a cell splits it; escape it as "\|" in the file if ever needed
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip("|"))]
        if current is None:
            current = (cells, [])
            tables[cells[0].lower()] = current
        elif not all(set(c) <= set("-: ") for c in cells):
            current[1].append(cells)
    return tables


def meta(text, key):
    m = re.search(rf"^{key}:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def esc(s):
    return html.escape(str(s))


def table(header, rows, status_col=None):
    out = ["<div class=scroll><table><thead><tr>"]
    out += [f"<th>{esc(h)}</th>" for h in header]
    out.append("</tr></thead><tbody>")
    for row in rows:
        status = row[status_col].lower() if status_col is not None and status_col < len(row) else ""
        out.append(f'<tr data-status="{esc(status)}">')
        for i, cell in enumerate(row):
            if i == status_col:
                out.append(f'<td><span class="pill {STATUS.get(status, "")}">{esc(cell)}</span></td>')
            else:
                out.append(f"<td>{esc(cell)}</td>")
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def plan_section(issues):
    phases, unsized = summarize(issues)
    total = sum(r["total"] for r in phases.values())
    remaining = sum(r["open"] for r in phases.values())
    rows = [[name, r["large"], r["medium"], r["small"], fmt(r["total"]), fmt(r["open"])]
            for name, r in sorted(phases.items())]
    parts = [
        "<section><h2>Plan</h2>",
        f'<div class=stats><div><b>{esc(fmt(total))}</b><span>Total ({total / 60:g} h)</span></div>'
        f'<div><b>{esc(fmt(remaining))}</b><span>Remaining ({remaining / 60:g} h)</span></div></div>',
        table(["Module (milestone)", "Large (2 h)", "Medium (1 h)", "Small (30 min)", "Total", "Remaining"], rows),
    ]
    if unsized:
        items = "".join(f"<li>#{esc(i.get('number', '?'))} {esc(i.get('title', ''))}</li>" for i in unsized)
        parts.append(f"<p class=note>Issues with no size label (not counted):</p><ul>{items}</ul>")
    parts.append("<p class=note>Work calendar: 1 day = 8 h, 1 week = 5 days, 1 month = 4 weeks, 1 year = 12 months.</p></section>")
    return "".join(parts)


CSS = """
:root{--bg:#fafaf9;--fg:#1c1917;--muted:#78716c;--line:#e7e5e4;--card:#fff;--ok:#15803d;--okbg:#dcfce7;--warn:#a16207;--warnbg:#fef9c3;--bad:#b91c1c;--badbg:#fee2e2;--accent:#1d4ed8}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#1c1917;--fg:#f5f5f4;--muted:#a8a29e;--line:#44403c;--card:#292524;--ok:#86efac;--okbg:#14532d;--warn:#fde047;--warnbg:#713f12;--bad:#fca5a5;--badbg:#7f1d1d;--accent:#93c5fd;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#1c1917;--fg:#f5f5f4;--muted:#a8a29e;--line:#44403c;--card:#292524;--ok:#86efac;--okbg:#14532d;--warn:#fde047;--warnbg:#713f12;--bad:#fca5a5;--badbg:#7f1d1d;--accent:#93c5fd;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 Inter,system-ui,-apple-system,sans-serif}
h1,h2{font-family:"Space Grotesk",Inter,system-ui,sans-serif;text-wrap:balance}td{font-variant-numeric:tabular-nums}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
main{max-width:1200px;margin:0 auto;padding-block:24px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}h1{font-size:1.6rem;margin:0 0 4px}h2{font-size:1.15rem;margin:32px 0 12px}
.sub,.note{color:var(--muted);font-size:.875rem}.stats{display:flex;flex-wrap:wrap;gap:12px;margin:16px 0}
.stats div{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;min-width:120px}
.stats b{display:block;font-size:1.1rem}.stats span{color:var(--muted);font-size:.8rem}
.controls{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.controls button,.controls input{font:inherit;padding:6px 12px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--fg)}
.controls button[aria-pressed="true"]{border-color:var(--accent);color:var(--accent);font-weight:600}.controls input{flex:1;min-width:180px}
.scroll{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--card)}
table{border-collapse:collapse;width:100%;min-width:720px}th,td{text-align:left;vertical-align:top;padding:8px 12px;border-bottom:1px solid var(--line)}
th{position:sticky;top:0;background:var(--card);font-size:.8rem;text-transform:uppercase;letter-spacing:.03em;color:var(--muted)}
tr:last-child td{border-bottom:0}.pill{display:inline-block;padding:1px 10px;border-radius:99px;font-size:.8rem;font-weight:600;white-space:nowrap}
.ok{color:var(--ok);background:var(--okbg)}.warn{color:var(--warn);background:var(--warnbg)}.bad{color:var(--bad);background:var(--badbg)}
"""

JS = """
let filter='all';const q=document.getElementById('q');
function apply(){const t=q.value.toLowerCase();document.querySelectorAll('#req tbody tr').forEach(r=>{
r.hidden=!((filter==='all'||r.dataset.status===filter)&&r.textContent.toLowerCase().includes(t))})}
document.querySelectorAll('[data-filter]').forEach(b=>b.onclick=()=>{filter=b.dataset.filter;
document.querySelectorAll('[data-filter]').forEach(x=>x.setAttribute('aria-pressed',x===b));apply()});q.oninput=apply;
"""


def render(text, issues=None, title="Project"):
    tables = parse_tables(text)
    header, rows = tables.get("id", (["ID", "Client requirement", "Module(s)", "Source", "In system", "Issues"], []))
    status_col = next((i for i, h in enumerate(header) if h.lower() == "in system"), None)
    counts = {k: sum(1 for r in rows if status_col is not None and r[status_col].lower() == k) for k in STATUS}
    log = tables.get("date")
    buttons = "".join(
        f'<button data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{label}</button>'
        for k, label in [("all", f"All ({len(rows)})"), ("no", f"No ({counts['no']})"),
                         ("partial", f"Partial ({counts['partial']})"), ("yes", f"Yes ({counts['yes']})")])
    body = [
        f"<main><h1>{esc(title)}</h1>",
        f"<p class=sub>Requirements traceability · Last updated {esc(meta(text, 'Last updated') or '-')}"
        f" · PR mode: {esc(meta(text, 'PR mode') or 'per issue')}"
        f" · Milestones: {esc(meta(text, 'Milestones') or 'per module')}</p>",
        f'<div class=stats><div><b>{len(rows)}</b><span>Requirements</span></div>'
        f'<div><b class="pill ok">{counts["yes"]}</b><span>In system</span></div>'
        f'<div><b class="pill warn">{counts["partial"]}</b><span>Partial</span></div>'
        f'<div><b class="pill bad">{counts["no"]}</b><span>Not yet</span></div></div>',
        "<section><h2>Requirements</h2>",
        f'<div class=controls>{buttons}<input id=q type=search placeholder="Search requirements, modules, sources" aria-label="Search"></div>',
        f'<div id=req>{table(header, rows, status_col)}</div></section>',
    ]
    if issues is not None:
        body.append(plan_section(issues))
    if log:
        body.append(f"<section><h2>Change log</h2>{table(*log)}</section>")
    body.append("</main>")
    # Artifact publish wraps this in <!doctype html><head><body>; a local file opens fine without it.
    return (f"<title>{esc(title)} Requirements</title>"
            f'<meta name="claude:viewport-fit-sides" content="cover">'
            f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@600&display=swap">'
            f"<style>{CSS}</style>{''.join(body)}<script>{JS}</script>")


def test():
    sample = """# Requirements Traceability

Last updated: 2026-12-15
PR mode: per milestone
Milestones: none

| ID | Client requirement | Module(s) | Source | In system | Issues |
|----|----|----|----|----|----|
| R1 | Register <email> | Auth | brief.pdf p.2 | Yes | #1 |
| R2 | Pay a \\| b | Payments | Chat | No | |

## Change log
| Date | Change | Approved by |
|---|---|---|
| 2026-12-15 | Initial | me |
"""
    t = parse_tables(sample)
    assert len(t["id"][1]) == 2 and t["id"][1][1][1] == "Pay a | b"
    assert t["date"][1][0][1] == "Initial"
    out = render(sample, [{"labels": [{"name": "large"}], "milestone": None, "state": "OPEN"}], "Demo")
    assert "&lt;email&gt;" in out and "per milestone" in out and "Milestones: none" in out and "2 hours" in out
    assert 'data-status="yes"' in out and "All (2)" in out
    print("ok")


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--test" in args:
        test()
        sys.exit()
    if len(args) < 2:
        sys.exit(__doc__)
    src, dst = args[0], args[1]
    issues = json.load(open(args[args.index("--issues") + 1])) if "--issues" in args else None
    title = args[args.index("--title") + 1] if "--title" in args else "Project"
    with open(src) as f:
        page = render(f.read(), issues, title)
    with open(dst, "w") as f:
        f.write(page)
    print(dst)
