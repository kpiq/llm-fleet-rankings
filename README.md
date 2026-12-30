# LLM Fleet Rankings

Point-in-time rankings of a local (self-hosted) LLM fleet and a cloud LLM fleet,
comparing models on quality, speed, and task fit.

Rendered site: https://kpiq.github.io/llm-fleet-rankings/

**Revision stamp:** local fleet Edition 2026-12-30.2 · canonical llama.cpp
sweep 2026-12-30 (4 runs, 8192-token cap) · Ocak v0.21.0 128K bundle
2026-12-29 · published 2026-12-30 (exact commit in git history).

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
llama.cpp GPU cell on the same GGUF and host: `Flint v1.1 (Q4_K_M)` 8.613
(v0.21.0, 128K), `Qwen3.8-35B-A3B (Q5_K_M)` 10.151 (v0.19.0, 128K),
`Qwen4-35B-A3B (UD-IQ4_XS)` 8.839 (v0.16.0, 16K), and archived
`Ornith-1.5-35B-A3B (Q4_K_M)` 9.935 (v0.19.0, 128K). `Muse Glimmer 1.5 30B
(INT4)` is a **llama.cpp Vulkan + DFlash draft** cell at 3.741 t/s
(Edition 2026-12-30.1 onward), beating Ocak's best 2.749 (v0.19.0, 128K). Each
model row notes the engine, run type, and measured context. Appendix A carries
the Oct-11 bench-text audit (historical) plus a 2026-12-30 audit of the four
families added since; Appendix B's routing matrix groups live and retired rows
with a Total column.

## Cloud Fleet - Current Snapshot

- [Current HTML report](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-quality.html)
- [2026-12-22 snapshot](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-2026-12-22.html)
- [2026-11-10 snapshot (AAII v5.0.1)](https://kpiq.github.io/llm-fleet-rankings/rankings/cloud/fleet-ranking-cloud-2026-11-10.html)

Cloud models are ranked by the **Artificial Analysis Intelligence Index
(AAII) v5.1** with claim classes (V/C/E/S/U) and cost-per-task figures. The
report also lists specialized and unrankable models separately.

## Ocak Engine Diagnostics - Current

- [Current benchmark diagnostics bundle](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/current/)
- [2026-12-29 v0.21.0 128K snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-29/)
- [2026-12-28 v0.20.0 128K snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-28/)
- [2026-12-26 v0.19.0 128K snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-26/)
- [2026-12-25 v0.17.0 128K snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-25/)
- [2026-12-24 v0.17.0 16K snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-24/)
- [2026-12-23 v0.16.0 snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-23/)
- [2026-12-22 v0.16.0 snapshot](https://kpiq.github.io/llm-fleet-rankings/benchmarks/ocak/2026-12-22/)

Current deployed engine: **Ocak v0.21.0** (upstream tag `1d73acb6…`,
deployed 2026-12-28), with 16-lane attention/DeltaNet kernels and explicit
Intel-integrated pins (`OCAK_VK_ATTN_SG16=2`, `OCAK_VK_DELTANET_SG16=1`,
`OCAK_VK_QMM_ANY_WIDTH=1`, `OCAK_QMMT_MIN=9`, `OCAK_GTT_RESERVE_MB=1536`).

Latest published diagnostic bundle: **Ocak v0.21.0** (upstream tag
`1d73acb6…`), 12 models × 4 runs (4 prompts × 1), quiesced, 8192-token cap,
temperature 0, seed 42, context **131072**, with the Intel 16-lane kernels
enabled and the explicit Intel-integrated pins above. This edition averaged
549.0–2363.0 emitted tokens per model with no cap hits; across the 10 common
models mean decode improved 9.95% vs the v0.20.0 128K baseline (7/10 improved;
Nemotron-3-Nano +30.1%, Nemotron-3.5-Lightning +27.7%, Cascade-3 +22.2%,
Gemma 4 26B +14.2%, Nemotron-3-Omni +13.1%, Qwen3.6 +7.8%; Muse −9.1%,
Gemma 3 4B −3.3%, Qwen4 −2.1%, Ornith-APEX −1.0%), and TTFT mean was −6.70%
(Nemotron-3-Nano 7.68→2.15 s). New wired models: Flint v1.1 8.613 t/s and
Granite 4.2 8B 5.418 t/s. Flint's Ocak GPU run replaces its llama.cpp GPU
cell in the local ranking (from Edition 2026-12-29.1 onward). The 8192-cap figures are
**not directly comparable** to the 512-token-cap series; the 2026-12-28
v0.20.0 128K, 2026-12-26 v0.19.0 128K, 2026-12-25 v0.17.0 128K and
2026-12-24 16K 8192-cap editions remain snapshots. The `current/` alias points
at the 2026-12-29 v0.21.0 128K bundle.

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
