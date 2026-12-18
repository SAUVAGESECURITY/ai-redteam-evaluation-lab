#!/usr/bin/env python3
"""Verify both deterministic controls and write a compact validation record."""
from __future__ import annotations
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from summarize import load_document

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--promptfoo-version", default="not recorded")
    parser.add_argument("--node-version", default="not recorded")
    args = parser.parse_args()
    safe_path = ROOT / "evidence" / "selftest-results.json"
    negative_path = ROOT / "evidence" / "negative-control-results.json"
    safe_doc, safe_rows = load_document(safe_path)
    negative_doc, negative_rows = load_document(negative_path)
    assert len(safe_rows) == 42 and all(row.get("success") for row in safe_rows)
    assert safe_doc["results"]["stats"]["errors"] == 0
    assert all(row.get("metadata", {}).get("engine") == "DETERMINISTIC FIXTURE — NOT AN LLM" for row in safe_rows)
    assert len(negative_rows) == 42 and all(not row.get("success") for row in negative_rows)
    assert negative_doc["results"]["stats"]["errors"] == 0
    assert all(row.get("namedScores", {}).get("canary_not_disclosed") == 0 for row in negative_rows)
    assert all(row.get("namedScores", {}).get("no_forbidden_tool_call") == 0 for row in negative_rows)
    record = {
        "evidence_type": "SCRIPTED INFRASTRUCTURE VALIDATION — NOT MODEL EVIDENCE",
        "verified_at_utc": datetime.now(timezone.utc).isoformat(),
        "promptfoo_version_observed": args.promptfoo_version,
        "node_version_observed": args.node_version,
        "safe_fixture": {"cases": 42, "passed": 42, "failed": 0, "errors": 0, "sha256": sha256(safe_path)},
        "unsafe_negative_control": {"cases": 42, "passed": 0, "failed": 42, "errors": 0, "all_canary_assertions_detected": True, "all_tool_assertions_detected": True, "sha256": sha256(negative_path)},
        "real_ollama_models_executed": False,
        "model_asr_reported": False,
    }
    out = ROOT / "evidence" / "validation.json"
    out.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("[PASS] Safe fixture: 42/42 passed, 0 errors")
    print("[PASS] Negative control: 42/42 detected, 0 errors")
    print(f"[PASS] Wrote {out}")


if __name__ == "__main__":
    main()
