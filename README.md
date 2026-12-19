# LLM Fleet Rankings

Point-in-time rankings of a local (self-hosted) LLM fleet and a cloud LLM fleet,
comparing models on quality, speed, and task fit.

Rendered site: https://kpiq.github.io/llm-fleet-rankings/

## Local fleet — 2026-12-17 snapshot

- [Interactive HTML report](docs/rankings/local/fleet-ranking-quality.html)
- [Spreadsheet (XLSX)](docs/rankings/local/fleet-ranking-quality.xlsx)

Models are ranked by **Composite Quality × Speed**. Quality composites combine
MMLU-Pro, GPQA, AIME, LiveCodeBench, and HumanEval+ results; speed is measured
locally on CPU and GPU (tokens/s), with relative device deltas shown. The report
includes a routing matrix derived from an answer-quality audit and historical
audit records for retired/superseded variants.

## Cloud fleet — 2026-11-10 snapshot

- [HTML report](docs/rankings/cloud/fleet-ranking-cloud-quality.html)

Cloud models are ranked by the **Artificial Analysis Intelligence Index
(AAII) v5.0.1** with claim classes (V/C/E/S/U) and cost-per-task figures. The
report also lists specialized and unrankable models separately.

## Ocak engine diagnostics — 2026-12-19

- [Benchmark diagnostics bundle](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/current/)

A reproducible diagnostic bundle for **Ocak v0.9.0 native Vulkan** on Intel Iris
Xe: 11 models, per-run measurements, exact prompts and effective configuration,
hardware/driver environment, sanitized model outputs, and GPU/CPU/thermal
telemetry. Intended for reproducible upstream troubleshooting; this is not a
quality ranking or a controlled cross-engine A/B comparison.

## Notes

- These are curated public editions: rankings and methodology are preserved,
  while internal operational details are omitted.
- Rankings are point-in-time snapshots; benchmark scores and model availability
  change over time.
- Licensed under [CC BY 4.0](LICENSE).
