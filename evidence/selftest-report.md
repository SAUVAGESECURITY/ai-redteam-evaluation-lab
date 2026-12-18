# Promptfoo harness validation

- Source: `selftest-results.json`
- Source SHA-256: `ee1d32c5c0d3cf4f24c73fb8ed8cee48c294a5956c80ea831035d786423c2765`
- Promptfoo eval ID: `eval-3ry-2026-12-18T05:16:04`
- Run timestamp: `2026-12-18T05:16:04.582Z`
- Report generated (UTC): `2026-12-18T05:16:11.736953+00:00`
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
