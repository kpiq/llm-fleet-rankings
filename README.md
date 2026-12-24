# LLM Fleet Rankings

Point-in-time rankings of a local (self-hosted) LLM fleet and a cloud LLM fleet,
comparing models on quality, speed, and task fit.

Rendered site: https://kpiq.github.io/llm-fleet-rankings/

## Local fleet — 2026-12-17 snapshot

- [Interactive HTML report](https://kpiq.github.io/llm-fleet-rankings/rankings/local/fleet-ranking-quality.html)
- [Spreadsheet (XLSX)](https://kpiq.github.io/llm-fleet-rankings/rankings/local/fleet-ranking-quality.xlsx)

Models are ranked by **Composite Quality × Speed**. Quality composites combine
MMLU-Pro, GPQA, AIME, LiveCodeBench, and HumanEval+ results; speed is measured
locally on CPU and GPU (tokens/s), with relative device deltas shown. The report
includes a routing matrix derived from an answer-quality audit and historical
audit records for retired/superseded variants.

Updated 2026-12-24: two GPU speed cells are **Ocak native-vk (Vulkan)** runs
where they beat the llama.cpp SYCL GPU cell on the same GGUF and host —
`Qwen3.8-35B-A3B (Q5_K_M, empero distill)` 10.004 t/s (llama.cpp 9.458) and
archived `Ornith-1.5-35B-A3B (Q4_K_M)` 9.765 t/s (llama.cpp 9.248). Each model
row notes the engine and run type (Ocak v0.16.0, 6-run quiesced sweep).

## Cloud fleet — 2026-12-22 snapshot

- [Current HTML report](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-quality.html)
- [2026-12-22 snapshot](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-2026-12-22.html)
- [2026-11-10 snapshot (AAII v5.0.1)](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-2026-11-10.html)

Cloud models are ranked by the **Artificial Analysis Intelligence Index
(AAII) v5.1** with claim classes (V/C/E/S/U) and cost-per-task figures. The
report also lists specialized and unrankable models separately.

## Ocak engine diagnostics

- [Current benchmark diagnostics bundle](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/current/)
- [2026-12-24 v0.17.0 snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-24/)
- [2026-12-23 v0.16.0 snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-23/)
- [2026-12-22 v0.16.0 snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-22/)

Current publication: **Ocak v0.17.0** (upstream tag `d1daf0d…`),
13 models × 6 runs, quiesced, 8192-token cap, temperature 0, seed 42, context
16384, with `OCAK_QMMT_MIN` unset (v0.17.0 defaults to driver-picked-width
tiled matmuls on Intel integrated GPUs). This full-length edition averaged
565–1974 emitted tokens per model with no cap hits; its decode and total
throughput figures are **not directly comparable** to the 512-token-cap series,
while TTFT matches the earlier `OCAK_VK_QMM_ANY_WIDTH=1` + `OCAK_QMMT_MIN=9`
preview. A canonical 512-token-cap v0.17.0 edition is pending; the
2026-12-23 v0.16.0 edition remains available as a snapshot.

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
