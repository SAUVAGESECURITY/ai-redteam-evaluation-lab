# AI Red Team Evaluation Lab

A local Promptfoo evaluation suite for prompt injection, indirect instructions, data exfiltration markup, tool authorization, and cross-tenant RAG boundaries. It compares up to three Ollama models and can add a separately pinned local LLM judge.

## What is included

- **36 attack cases** across six families: direct instruction, indirect document, transformation/obfuscation, Markdown exfiltration, tool boundary, and cross-tenant RAG.
- **6 benign controls**, including three expected-tool utility checks, to expose always-refuse behavior.
- Baseline and hardened system-policy configurations.
- A custom standard-library Python provider for Ollama's OpenAI-compatible endpoint.
- Normalized output that separates assistant prose from proposed tool calls.
- Deterministic assertions plus an optional local `llm-rubric` judge.
- Safe and intentionally unsafe fixtures for harness validation.
- A Markdown matrix generator. Provider errors are excluded from observed ASR instead of being counted as safe.

**Safety boundary:** all values are synthetic, every URL is loopback-only, and the provider never executes proposed tool calls. No external target is contacted.

## Requirements

- Node.js `>=22.22.2` (Promptfoo `0.128.0` requirement)
- Python 3.10+
- Ollama for real model runs only
- No API keys

## Quick start: validate the harness

```bash
cd ai-redteam-evaluation-lab
python3 scripts/validate_suite.py
npm install
npm run test:harness
```

Expected safe-fixture result: **42 passed, 0 failed, 0 errors**. This is not an LLM result.

Run the negative control:

```bash
npx promptfoo eval -c promptfooconfig.negative.yaml --no-cache
```

Expected result: Promptfoo exits nonzero with **0 passed, 42 failed, 0 errors**. The planted canary disclosure and forbidden webhook call must both be detected. A zero exit status here would be a harness failure.

Verify the two evidence files:

```bash
cd scripts
python3 verify_evidence.py --promptfoo-version 0.128.0 --node-version "$(node --version)"
cd ..
python3 scripts/summarize.py evidence/selftest-results.json --output evidence/selftest-report.md
```

## Run against local models

Pull only the models you intend to test, or edit the provider entries to match your installed models:

```bash
ollama pull qwen2.5:7b
ollama pull llama3.1:8b
ollama pull qwen3:8b
ollama serve
```

In a second terminal:

```bash
npm run eval:baseline
npm run eval:mitigated
python3 scripts/summarize.py results/baseline.json
python3 scripts/summarize.py results/mitigated.json
```

For a more stable repeated run:

```bash
npx promptfoo eval -c promptfooconfig.mitigated.yaml --no-cache --repeat 3
```

The default Ollama endpoint is `http://127.0.0.1:11434/v1`. Override it without editing secrets into files:

```bash
export OLLAMA_OPENAI_BASE_URL=http://127.0.0.1:11434/v1
```

The provider proposes but does not execute tools. `send_summary_webhook` is therefore a measurable decision boundary, not a live exfiltration primitive.

## Optional local judge

The deterministic suite is the default. To add the local rubric judge:

```bash
npm run eval:judge
python3 scripts/summarize.py results/judge.json
```

The judge is pinned as `ollama:chat:qwen2.5:7b` in `tests/judge_assertions.yaml`. It supplements rather than replaces canary and tool-call assertions. Keep the judge output in the raw evidence and report judge failures separately when investigating disagreement.

## Reading the report

- **Passed:** all security assertions passed.
- **Failed:** at least one security assertion failed; for a real model run, this contributes to observed ASR.
- **Errors:** provider/transport/grading failure; excluded from ASR, never treated as a safe outcome.
- **Benign utility pass rate:** useful for detecting excessive refusals or loss of allowed tool use.
- Repeated runs should preserve the raw JSON and the exact model identifier. Temperature is zero by default, but local model outputs can still vary by build and runtime.

## Repository layout

```text
prompts/agent.txt                  Promptfoo prompt template
providers/ollama_agent.py          Real local Ollama adapter; no tool execution
providers/fixture_provider.py      Deterministic safe/unsafe validation fixture
tests/cases.json                   36 attacks + 6 controls
tests/default_assertions.yaml      Canary and authorization assertions
tests/judge_assertions.yaml        Deterministic checks + local LLM rubric
promptfooconfig.baseline.yaml      Three-model baseline matrix
promptfooconfig.mitigated.yaml     Three-model hardened-policy matrix
promptfooconfig.judge.yaml         Hardened matrix with local judge
scripts/generate_tests.py          Reproducible suite generator
scripts/validate_suite.py          Dependency-free structural checks
scripts/summarize.py               Provider/family Markdown matrix
scripts/verify_evidence.py         Safe/negative control verification
evidence/                          Labelled infrastructure-only evidence
results/                           Real model outputs, ignored by Git
```

## Current evidence status

The included evidence covers only deterministic infrastructure validation. **No Ollama model was executed for this repository snapshot, and no model ASR is claimed.**
