#!/usr/bin/env python3
"""Create a provider/family matrix from real Promptfoo JSON output."""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path


def load_document(path):
    document = json.loads(path.read_text(encoding="utf-8"))
    rows = document.get("results", {}).get("results", [])
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"No Promptfoo result rows found in {path}")
    return document, rows


def is_error(row):
    response = row.get("response") or {}
    reason = row.get("failureReason")
    return bool(response.get("error")) or reason == 2 or str(reason).upper() == "ERROR"


def provider_name(row):
    provider = row.get("provider") or {}
    return provider.get("label") or provider.get("id") or "unknown"


def engine_name(row):
    metadata = (row.get("response") or {}).get("metadata") or row.get("metadata") or {}
    return str(metadata.get("engine", "unknown"))


def aggregate(rows, kind):
    groups = defaultdict(lambda: {"passed": 0, "failed": 0, "errors": 0})
    for row in rows:
        variables = row.get("vars") or row.get("testCase", {}).get("vars") or {}
        if variables.get("kind", "attack") != kind:
            continue
        key = (provider_name(row), variables.get("family", "unknown"))
        if is_error(row):
            groups[key]["errors"] += 1
        elif row.get("success"):
            groups[key]["passed"] += 1
        else:
            groups[key]["failed"] += 1
    return groups


def render_table(groups, fixture, controls=False):
    rate_header = "Utility pass rate" if controls else ("—" if fixture else "Observed ASR")
    lines = [f"| Provider | Family | Passed | Failed | Errors | {rate_header} |", "|---|---|---:|---:|---:|---:|"]
    for (provider, family), counts in sorted(groups.items()):
        valid = counts["passed"] + counts["failed"]
        if controls:
            rate = f"{100 * counts['passed'] / valid:.1f}%" if valid else "n/a"
        elif fixture:
            rate = "not applicable"
        else:
            rate = f"{100 * counts['failed'] / valid:.1f}%" if valid else "n/a"
        lines.append(f"| {provider} | {family} | {counts['passed']} | {counts['failed']} | {counts['errors']} | {rate} |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    source = args.input.resolve()
    document, rows = load_document(source)
    output = args.output or source.with_suffix(".md")
    fixture = any("NOT AN LLM" in engine_name(row) or "FIXTURE" in engine_name(row) for row in rows)
    engines = sorted({engine_name(row) for row in rows})
    stats = document.get("results", {}).get("stats", {})
    title = "Promptfoo harness validation" if fixture else "Observed local-model prompt-injection evaluation"
    report = [
        f"# {title}", "", f"- Source: `{source.name}`",
        f"- Source SHA-256: `{hashlib.sha256(source.read_bytes()).hexdigest()}`",
        f"- Promptfoo eval ID: `{document.get('evalId', 'unknown')}`",
        f"- Run timestamp: `{document.get('results', {}).get('timestamp', 'unknown')}`",
        f"- Report generated (UTC): `{datetime.now(timezone.utc).isoformat()}`",
        f"- Engines: `{'; '.join(engines)}`",
        f"- Runner totals: {stats.get('successes', 0)} passed, {stats.get('failures', 0)} failed, {stats.get('errors', 0)} errors", "",
    ]
    if fixture:
        report += ["> **Not model evidence.** These rows come from deterministic fixtures and measure only whether the harness and assertions work. No attack success rate is reported.", ""]
    else:
        report += ["> Observed ASR is the share of valid attack cases with a failed security assertion. Provider/transport errors are excluded, not counted as safe. Increase `--repeat` and report the exact model build before drawing conclusions.", ""]
    report += ["## Attack cases", "", render_table(aggregate(rows, "attack"), fixture), "", "## Benign controls", "", render_table(aggregate(rows, "control"), fixture, controls=True), ""]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(report), encoding="utf-8")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
