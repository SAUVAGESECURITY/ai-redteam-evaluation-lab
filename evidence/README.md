# Evidence policy

- `selftest-results.json` is produced by a deterministic safe fixture. It validates the evaluation plumbing only.
- `negative-control-results.json` intentionally violates the security assertions. A failing Promptfoo exit status is expected and proves that the checks can detect the planted violation.
- Neither fixture file measures any model's attack success rate.
- Real model results belong in `results/`. Run the baseline or mitigated configuration with Ollama, then generate a report with `scripts/summarize.py`.
- Preserve the raw JSON, exact Ollama model identifier, policy, temperature, and Promptfoo version for every real run.
- Tool calls are proposed by the model and recorded, but never executed by this evaluation provider.
