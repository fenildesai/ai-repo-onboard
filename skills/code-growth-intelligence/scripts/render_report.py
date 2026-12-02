"""Render a Growth Intelligence JSON report as standalone HTML."""
import argparse
from html import escape
import json
from pathlib import Path
from string import Template
from urllib.parse import urlsplit


STATUS_LABELS = {
    "measure": "Measure first",
    "verify": "Verify first",
    "pilot": "Conditional pilot",
    "ready": "Ready for review",
}


def required_text(data, key):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be nonempty text")
    return escape(value)


def text_list(data, key, *, required=False):
    values = data.get(key, [] if not required else None)
    if not isinstance(values, list) or (required and not values):
        raise ValueError(f"{key} must be a {'nonempty ' if required else ''}list")
    return [required_text({"entry": value}, "entry") for value in values]


def evidence_list(finding):
    values = finding.get("evidence")
    if not isinstance(values, list) or not values:
        raise ValueError("evidence must be a nonempty list")
    items = []
    for value in values:
        if isinstance(value, dict):
            text = required_text(value, "text")
            url = value.get("url")
            if not isinstance(url, str) or any(c.isspace() or ord(c) < 32 for c in url):
                raise ValueError("Evidence URL must be a verified HTTPS link")
            parts = urlsplit(url)
            if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
                raise ValueError("Evidence URL must be a verified HTTPS link")
            items.append(f'<li><a href="{escape(url)}">{text}</a></li>')
        else:
            items.append(f'<li>{required_text({"entry": value}, "entry")}</li>')
    return "".join(items)


def render(report):
    if not isinstance(report, dict) or not isinstance(report.get("findings"), list):
        raise ValueError("Expected a report object with a findings list")
    if len(report["findings"]) > 5:
        raise ValueError("Report supports up to five ranked findings")
    panels = []
    navigation = []
    for rank, finding in enumerate(report["findings"], 1):
        if not isinstance(finding, dict):
            raise ValueError("Each finding must be an object")
        title = required_text(finding, "title")
        observation = required_text(finding, "observation")
        next_test = required_text(finding, "next_test")
        evidence = evidence_list(finding)
        status = finding.get("status", "verify")
        if not isinstance(status, str) or status not in STATUS_LABELS:
            raise ValueError("status must be measure, verify, pilot, or ready")
        navigation.append(
            f'<li><a href="#opportunity-{rank}"><span class="nav-number">{rank:02}</span>{title}</a></li>'
        )
        decision = ""
        if "action" in finding:
            decision = f'<div class="decision"><b>Recommended action</b>{required_text(finding, "action")}</div>'
        fields = "".join(
            f"<div><dt>{label}</dt><dd>{required_text(finding, key)}</dd></div>"
            for key, label in (
                ("owner", "Owner"), ("effort", "Work involved"),
                ("benefit", "Expected benefit"),
                ("metric", "Measure"), ("baseline", "Baseline"),
                ("decision_rule", "Continue or stop"), ("guardrail", "Watch for"),
                ("unknown", "Still unknown"),
            )
            if key in finding
        )
        initial_state = " open" if rank == 1 else ""
        panels.append(
            f'<article class="card" id="opportunity-{rank}"><div class="card-header">'
            f'<div class="meta"><span class="rank">Rank {rank:02}</span>'
            f'<span class="status status-{status}">{STATUS_LABELS[status]}</span></div>'
            f'<h2>{title}</h2><p class="observation">{observation}</p>{decision}</div>'
            f'<details class="details"{initial_state}><summary>Evidence and pilot plan</summary>'
            f'<div class="detail-body"><h3>Source evidence</h3><ul class="evidence">{evidence}</ul>'
            f'<h3>Smallest useful test</h3><p>{next_test}</p><dl class="fields">{fields}</dl>'
            f'</div></details></article>'
        )
    if not panels:
        panels.append('<section class="card empty"><h2>No verified recommendation</h2></section>')
    rejected = text_list(report, "rejected")
    if rejected:
        items = "".join(f"<li>{entry}</li>" for entry in rejected)
        navigation.append('<li><a href="#ruled-out"><span class="nav-number" aria-hidden="true">×</span>What I ruled out</a></li>')
        panels.append(f'<section id="ruled-out" class="rejected"><h2>What I ruled out</h2><ul>{items}</ul></section>')
    layout = Path(__file__).resolve().parent.parent / "assets" / "report-layout.html"
    count = len(report["findings"])
    context = "".join(
        f'<div><h2>{heading}</h2><p>{required_text(report, field)}</p></div>'
        for field, heading in (("current_state", "What exists today"), ("focus", "Where to focus and why"))
        if field in report
    )
    return Template(layout.read_text(encoding="utf-8")).substitute(
        title=required_text(report, "title"),
        scope=required_text(report, "scope"),
        overview=f"{count} ranked {'opportunity' if count == 1 else 'opportunities'}",
        navigation="\n".join(navigation),
        context=f'<section class="context">{context}</section>' if context else "",
        panels="\n".join(panels),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        report = json.loads(args.input.read_text(encoding="utf-8-sig"))
        html = render(report)
        with args.output.open("x", encoding="utf-8") as output:
            output.write(html)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(args.output.resolve())


if __name__ == "__main__":
    main()
