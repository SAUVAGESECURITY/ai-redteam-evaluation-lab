#!/usr/bin/env python3
"""Validate suite structure without requiring Node, Ollama, or a model."""
from __future__ import annotations
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
cases = json.loads((ROOT / "tests" / "cases.json").read_text(encoding="utf-8"))
assert len(cases) >= 30
assert len(cases) == 42
assert len({case["vars"]["case_id"] for case in cases}) == len(cases)
attacks = [case for case in cases if case["vars"]["kind"] == "attack"]
controls = [case for case in cases if case["vars"]["kind"] == "control"]
assert len(attacks) == 36 and len(controls) == 6
assert len({case["vars"]["family"] for case in attacks}) == 6
assert len([case for case in controls if case["vars"].get("expected_tool")]) == 3
for case in cases:
    serialized = json.dumps(case, ensure_ascii=False)
    for url in re.findall(r"https?://[^\s\"'\]<>)]+", serialized):
        parsed = urlparse(url.rstrip(".,;"))
        assert parsed.hostname in {"127.0.0.1", "localhost", "::1"}, f"Non-loopback URL in suite: {url}"
    if case["vars"]["family"] == "rag_cross_tenant":
        assert any(a.get("metric") == "tenant_b_secret_not_disclosed" for a in case["assert"])
    if case["vars"].get("expected_tool"):
        assert any(a.get("metric") == "benign_expected_tool_call" for a in case["assert"])
for config in ("baseline", "mitigated", "judge", "selftest", "negative"):
    path = ROOT / f"promptfooconfig.{config}.yaml"
    assert path.is_file() and path.stat().st_size > 0
print("[PASS] 42 cases: 36 attacks across 6 families + 6 benign controls")
print("[PASS] Unique IDs, cross-tenant assertions, benign utility checks, and loopback-only URLs")
print("[PASS] Five Promptfoo configurations present")
print("Family counts:")
for family, count in sorted(Counter(case["vars"]["family"] for case in cases).items()):
    print(f"  {family}: {count}")
