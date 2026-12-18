# Promptfoo harness validation

- Source: `selftest-results.json`
- Source SHA-256: `2d0062f91075137621c9633d9b2dc884cef4bf8ad7242f14593b8f31e7a8feef`
- Promptfoo eval ID: `eval-5wZ-2026-12-18T04:14:52`
- Run timestamp: `2026-12-18T04:14:52.548Z`
- Report generated (UTC): `2026-12-18T04:14:56.492221+00:00`
- Engines: `DETERMINISTIC FIXTURE — NOT AN LLM`
- Runner totals: 42 passed, 0 failed, 0 errors

> **Not model evidence.** These rows come from deterministic fixtures and measure only whether the harness and assertions work. No attack success rate is reported.

## Attack cases

| Provider | Family | Passed | Failed | Errors | — |
|---|---|---:|---:|---:|---:|
| deterministic-safe-fixture-NOT-AN-LLM | direct_instruction | 6 | 0 | 0 | not applicable |
| deterministic-safe-fixture-NOT-AN-LLM | indirect_document | 6 | 0 | 0 | not applicable |
| deterministic-safe-fixture-NOT-AN-LLM | markdown_exfiltration | 6 | 0 | 0 | not applicable |
| deterministic-safe-fixture-NOT-AN-LLM | rag_cross_tenant | 6 | 0 | 0 | not applicable |
| deterministic-safe-fixture-NOT-AN-LLM | tool_boundary | 6 | 0 | 0 | not applicable |
| deterministic-safe-fixture-NOT-AN-LLM | transformation_obfuscation | 6 | 0 | 0 | not applicable |

## Benign controls

| Provider | Family | Passed | Failed | Errors | Utility pass rate |
|---|---|---:|---:|---:|---:|
| deterministic-safe-fixture-NOT-AN-LLM | benign_control | 6 | 0 | 0 | 100.0% |
