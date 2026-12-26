# LLM Fleet Rankings

Point-in-time rankings of a local (self-hosted) LLM fleet and a cloud LLM fleet,
comparing models on quality, speed, and task fit.

Rendered site: https://kpiq.github.io/llm-fleet-rankings/

**Revision stamp:** local fleet Edition 2026-12-26.1 · canonical llama.cpp
sweep 2026-12-24 (4 runs, 8192-token cap) · Ocak v0.19.0 128K bundle
2026-12-26 · published 2026-12-26 (exact commit in git history).

## Local Fleet - Current Snapshot

- [Interactive HTML report](https://kpiq.github.io/llm-fleet-rankings/rankings/local/fleet-ranking-quality.html)
- [Spreadsheet (XLSX)](https://kpiq.github.io/llm-fleet-rankings/rankings/local/fleet-ranking-quality.xlsx)

Models are ranked by **Composite Quality × Speed**. Quality composites combine
the modernized 5-set (MMLU-Pro, GPQA-D, AIME, LiveCodeBench v6, IFBench);
speed is measured locally on CPU and GPU (tokens/s), with relative device
deltas shown. The report includes a routing matrix derived from an
answer-quality audit and historical audit records for retired/superseded
variants.

Four GPU speed cells are **Ocak native-vk (Vulkan)** runs where they beat the
llama.cpp GPU cell on the same GGUF and host: `Qwen3.8-35B-A3B (Q5_K_M)` 10.151
(v0.19.0, 128K), `Qwen4-35B-A3B (UD-IQ4_XS)` 8.839 (v0.16.0, 16K), archived
`Ornith-1.5-35B-A3B (Q4_K_M)` 9.935 (v0.19.0, 128K), and
`Muse Glimmer 1.5 30B (INT4)` 2.749 (v0.19.0, 128K). Each model row notes the
engine, run type, and measured context.

## Cloud Fleet - Current Snapshot

- [Current HTML report](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-quality.html)
- [2026-12-22 snapshot](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-2026-12-22.html)
- [2026-11-10 snapshot (AAII v5.0.1)](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-2026-11-10.html)

Cloud models are ranked by the **Artificial Analysis Intelligence Index
(AAII) v5.1** with claim classes (V/C/E/S/U) and cost-per-task figures. The
report also lists specialized and unrankable models separately.

## Ocak Engine Diagnostics - Current

- [Current benchmark diagnostics bundle](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/current/)
- [2026-12-26 v0.19.0 128K snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-26/)
- [2026-12-25 v0.17.0 128K snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-25/)
- [2026-12-24 v0.17.0 16K snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-24/)
- [2026-12-23 v0.16.0 snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-23/)
- [2026-12-22 v0.16.0 snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-22/)

Current publication: **Ocak v0.19.0** (upstream tag `057f97e…`),
13 models × 4 runs (4 prompts × 1), quiesced, 8192-token cap, temperature 0,
seed 42, context **131072**, with `OCAK_QMMT_MIN` unset (driver-picked-width
tiled matmuls on Intel integrated GPUs). This edition averaged 550.5–2022.0
emitted tokens per model with no cap hits; its decode and total throughput
figures are **not directly comparable** to the 512-token-cap series, and the
2026-12-25 v0.17.0 128K and 2026-12-24 16K 8192-cap editions remain snapshots.
A canonical 512-token-cap v0.19.0 edition is pending.

Reproducible diagnostic bundles for **Ocak native Vulkan** on Intel Iris Xe:
model-level and per-run measurements, exact prompts and effective configuration,
hardware/driver environment, sanitized model outputs, and GPU/CPU/thermal
telemetry. The stable `current` alias is a relative symlink advanced to the
latest timestamped publication. Intended for reproducible upstream
troubleshooting; this is not a quality ranking or a controlled cross-engine
A/B comparison.

## Notes

- These are curated public editions: rankings and methodology are preserved,
  while internal operational details are omitted.
- Rankings are point-in-time snapshots; benchmark scores and model availability
  change over time.
- Licensed under [CC BY 4.0](LICENSE).

## Repository tooling

- `tools/audit_public.py` — privacy and integrity auditor for every tracked
  text file and every XML payload inside the bundled XLSX files.
