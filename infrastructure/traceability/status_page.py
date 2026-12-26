"""The project status page: dev and main side by side, as one HTML file."""

from __future__ import annotations

from html import escape

CHANNELS = {
    "dev": ("Development", "Built every night from the dev branch"),
    "main": ("Release", "Built when a version is released"),
}
RESULTS = {
    "pass": ("good", "✓", "Pass"),
    "fail": ("bad", "✕", "Fail"),
    "not_run": ("open", "○", "Not run"),
    "no_test": ("open", "–", "No test"),
}
COVERAGE_ROWS = (
    "brief_covered",
    "uc_covered",
    "req_arch",
    "req_test",
    "req_pass",
    "arch_test",
    "arch_pass",
    "tc_pass",
)

STYLE = """
:root{color-scheme:light;--page:#f9f9f9;--surface:#fff;--ink:#191919;--ink2:#666;--line:#e7e7e7;
--accent:#1757ac;--fill:#257de0;--track:#cce3fd;--good:#0aac23;--bad:#dc3c3d;--open:#8a8a8a}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--page:#0b0b0b;--surface:#191919;--ink:#efefef;
--ink2:#9c9c9c;--line:#303030;--accent:#84b9f3;--fill:#338ced;--track:#0e3d7e;--open:#8a8a8a}}
*{box-sizing:border-box}
body{margin:0;background:var(--page);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1080px;margin:0 auto;padding:32px 20px 64px}
header{display:flex;align-items:center;gap:14px;margin-bottom:28px}
header img{width:48px;height:48px}
h1{font-size:26px;line-height:1.2;margin:0}
header p{margin:2px 0 0;color:var(--ink2)}
h2{font-size:18px;margin:40px 0 10px}
a{color:var(--accent)}
.channels{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:16px}
.channel{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:18px 20px}
.channel h2{margin:0}
.channel p{margin:2px 0 12px;color:var(--ink2)}
.channel dl{display:grid;grid-template-columns:auto 1fr;gap:2px 14px;margin:0 0 14px}
.channel dt{color:var(--ink2)}
.channel dd{margin:0;overflow-wrap:anywhere}
.open{display:inline-block;padding:7px 14px;border-radius:6px;background:var(--accent);color:var(--surface);
text-decoration:none;font-weight:600}
.open:hover{text-decoration:underline}
.scroll{overflow-x:auto;background:var(--surface);border:1px solid var(--line);border-radius:8px}
table{width:100%;border-collapse:collapse}
th,td{padding:8px 14px;text-align:left;vertical-align:middle;border-top:1px solid var(--line)}
thead tr:first-child th{border-top:0}
thead th{color:var(--ink2);font-weight:600;font-size:13px}
th[scope=row]{font-weight:400}
.group{border-left:1px solid var(--line)}
.id{white-space:nowrap;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:13px}
.n{font-variant-numeric:tabular-nums;white-space:nowrap}
.cov{display:grid;grid-template-columns:minmax(80px,1fr) 7.5em;gap:12px;align-items:center;min-width:200px}
.meter{height:8px;border-radius:4px;background:var(--track);overflow:hidden}
.meter i{display:block;height:100%;border-radius:4px;background:var(--fill)}
.state{white-space:nowrap}
.state b{display:inline-block;width:1.2em;font-weight:700}
.good b{color:var(--good)}.bad b{color:var(--bad)}.open-state b{color:var(--open)}
.muted{color:var(--ink2)}
.note{display:block;color:var(--ink2);font-size:13px}
.empty{padding:16px 20px;margin:0;color:var(--ink2)}
"""


def state(kind: str, icon: str, label: str) -> str:
    css = "open-state" if kind == "open" else kind
    return f'<span class="state {css}"><b aria-hidden="true">{icon}</b>{label}</span>'


def yes_no(value: bool) -> str:
    return state("good", "✓", "Yes") if value else state("open", "–", "No")


def result(value: str) -> str:
    return state(*RESULTS[value])


def channel_card(channel: str, report: dict | None, repo_url: str) -> str:
    title, about = CHANNELS[channel]
    if report is None:
        body = '<p class="muted">Nothing published yet.</p>'
    else:
        commit = escape(report["commit"])
        body = (
            f"<dl><dt>Version</dt><dd>{escape(report['version'])}</dd>"
            f'<dt>Commit</dt><dd><a href="{repo_url}/commit/{commit}">{commit[:7]}</a></dd>'
            f"<dt>Built</dt><dd>{escape(report['generated'])}</dd></dl>"
            f'<a class="open" href="{channel}/index.html">Open {channel} documentation</a>'
        )
    return f'<section class="channel"><h2>{title}</h2><p>{about}</p>{body}</section>'


def coverage_cell(report: dict | None, key: str) -> str:
    if report is None:
        return '<td class="group muted">Not published</td>'
    done, total = report["metrics"][key]
    if not total:
        return '<td class="group muted">No items yet</td>'
    share = 100 * done // total
    note = ""
    if key == "tc_pass":
        failing, open_ = report["metrics"]["tc_fail"][0], report["metrics"]["tc_not_run"][0]
        if failing or open_:
            note = f'<span class="note">{failing} failing, {open_} without a result</span>'
    return (
        f'<td class="group"><div class="cov"><div class="meter"><i style="width:{share}%"></i></div>'
        f'<span class="n">{done} / {total} ({share} %)</span></div>{note}</td>'
    )


def coverage_table(reports: dict, labels: dict) -> str:
    rows = "".join(
        f'<tr><th scope="row">{labels[key]}</th>' + "".join(coverage_cell(reports[c], key) for c in CHANNELS) + "</tr>"
        for key in COVERAGE_ROWS
    )
    head = "".join(f'<th scope="col" class="group">{c}</th>' for c in CHANNELS)
    return (
        f'<div class="scroll"><table><thead><tr><th scope="col">Metric</th>{head}</tr></thead>'
        f"<tbody>{rows}</tbody></table></div>"
    )


def item_table(kind: str, reports: dict, columns: list[tuple[str, callable]]) -> str:
    """One row per item, with the same columns for dev and main."""
    found = {c: {i["id"]: i for i in (reports[c] or {"items": {kind: []}})["items"][kind]} for c in CHANNELS}
    ids = sorted(set(found["dev"]) | set(found["main"]))
    if not ids:
        return '<div class="scroll"><p class="empty">None written yet.</p></div>'

    rows = []
    for item_id in ids:
        cells = []
        for channel in CHANNELS:
            item = found[channel].get(item_id)
            if item is None:
                cells.append(f'<td class="group muted" colspan="{len(columns)}">Not in {channel}</td>')
                continue
            for n, (_, show) in enumerate(columns):
                cells.append(f"<td{' class=group' if n == 0 else ''}>{show(item)}</td>")
        channel = "dev" if item_id in found["dev"] else "main"
        item = found[channel][item_id]
        link = f"{channel}/{item['url']}" if item["url"] else f"{channel}/index.html"
        rows.append(
            f'<tr><td class="id"><a href="{escape(link)}">{escape(item_id)}</a></td>'
            f"<td>{escape(item['title'])}</td>{''.join(cells)}</tr>"
        )
    groups = "".join(f'<th class="group" colspan="{len(columns)}" scope="colgroup">{c}</th>' for c in CHANNELS)
    names = "".join(
        f'<th scope="col"{" class=group" if n == 0 else ""}>{name}</th>'
        for _ in CHANNELS
        for n, (name, _show) in enumerate(columns)
    )
    return (
        '<div class="scroll"><table><thead>'
        f'<tr><th rowspan="2" scope="col">ID</th><th rowspan="2" scope="col">Title</th>{groups}</tr>'
        f"<tr>{names}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>"
    )


def problem_list(reports: dict) -> str:
    items = "".join(
        f"<li>{channel}: {escape(problem)}</li>"
        for channel in CHANNELS
        for problem in (reports[channel] or {"problems": []})["problems"]
    )
    return f"<h2>Problems</h2><ul>{items}</ul>" if items else ""


def render(reports: dict[str, dict | None], labels: dict[str, str], repo_url: str) -> str:
    repo_url = escape(repo_url)
    logo = next((f"{c}/_static/logo.svg" for c in CHANNELS if reports[c]), None)
    icon = f'<link rel="icon" href="{logo}">' if logo else ""
    image = f'<img src="{logo}" alt="">' if logo else ""
    cards = "".join(channel_card(c, reports[c], repo_url) for c in CHANNELS)
    requirements = item_table(
        "req",
        reports,
        [
            ("Architecture", lambda i: yes_no(i["has_arch"])),
            ("Test case", lambda i: yes_no(i["has_test"])),
            ("Result", lambda i: result(i["result"])),
        ],
    )
    architecture = item_table(
        "arch",
        reports,
        [
            ("Test case", lambda i: yes_no(i["has_test"])),
            ("Result", lambda i: result(i["result"])),
        ],
    )
    tests = item_table("tc", reports, [("Result", lambda i: result(i["result"]))])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ODD Departure Check: project status</title>
{icon}
<style>{STYLE}</style>
</head>
<body>
<main>
<header>{image}<div><h1>ODD Departure Check</h1>
<p>Documentation, coverage and test results. <a href="{repo_url}">Repository</a></p></div></header>
<div class="channels">{cards}</div>
<h2>Coverage</h2>
{coverage_table(reports, labels)}
<h2>Requirements</h2>
{requirements}
<h2>Architecture</h2>
{architecture}
<h2>Test cases</h2>
{tests}
{problem_list(reports)}
</main>
</body>
</html>
"""
