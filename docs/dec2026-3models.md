# December 2026 3-model addition

Collected 2026-12-26T10:38:56.461256-08:00 through 2026-12-26T19:56:59.614518-08:00 on the same Apple M1 Max machine with 64 GB of unified RAM.

**90 fresh scored cases: 3 newly installed oMLX models × the same 10 daily questions × 3 sequential trials.**

- `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` (**Muse Glimmer 1.5** — DFlash2 enabled with `Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` draft model)
- `Qwen4-35B-A3B-oQ4e-mtp` (**Qwen4 oQ4e** — MTP + PLE SSD offload enabled)
- `Qwen4-35B-A3B-oQ6e-mtp` (**Qwen4 oQ6e** — MTP + forced PLE SSD offload)

## Protocol and adaptations

Prompts, initial CLI guides, per-question seeds, sampling/thinking budgets (`temperature=0.6`, `top_p=0.95`, `top_k=20`, `max_tokens=4096`, `thinking_budget=1024`, `reasoning_effort=medium`), 600-second / 12-request limits, Seatbelt default-deny sandbox, loopback broker, grading rules, and frozen inputs (both Oct 2026 calendar windows and the redacted Frigate log) are byte-identical to Trial #3. Local Downloads/Movies inventory and live Google/Home Assistant/Frigate reads used fresh per-case source receipts.

Two environment updates applied compared to the October 2026 10-model cohort:

1. **Pi CLI `1.10.0`** (replacing `1.4.0`, which was no longer installed on the host).
2. **Muse Glimmer 1.5 chat template:** Muse Glimmer 1.5 expects `reasoning_effort` (`low`/`medium`/`high`/`xhigh`) rather than Muse 1.0’s `reasoning_strength`; the runner mapped `medium` thinking to `reasoning_effort="medium"` while keeping the same 1,024-token thinking budget.

## Preflight, exclusions, and audit

- Boundary preflight: **38/38** checks passed (Seatbelt default-deny, broker read-only allowlist, Pi `1.10.0` inside boundary).
- Grader controls: **25/25** checks passed.
- Sandboxed real-Pi integration probes: **3/3** passed (one per model).
- Infrastructure exclusions: **6** Trial #3 `gws_*` attempts (`gws_drive_storage`, `gws_calendar_conflicts`, `gws_meeting_slots` for `Qwen4-35B-A3B-oQ4e-mtp` and `Qwen4-35B-A3B-oQ6e-mtp`) failed during an external internet/DNS outage (`client error (Connect): operation timed out` to `www.googleapis.com`). Those 6 attempts were archived to `infrastructure-events.jsonl` and cleanly re-run once connectivity returned. No non-infrastructure failures were retried.
- Final saved-evidence audit: **820/820** checks passed, including identical regrading and native-metric replay across all 90 cases, non-overlapping case lifetimes, unchanged host/baseline files, and **zero Google mutation dispatches** across all attempts and controls.

## Download and inspect

- [All 90 December 2026 scored records](../data/daily/dec2026-3models.jsonl.gz?raw=1)
- [Recorded models, tasks and settings](../metadata/dec2026-3models-manifest.json.gz?raw=1)
- [Original native aggregate summary](../metadata/dec2026-3models-summary.json.gz?raw=1)
- [Complete saved-evidence audit](../metadata/dec2026-3models-audit.json.gz?raw=1)
- [Trusted December 2026 runner source](../code/dec2026-3models-runner.py.gz?raw=1)
- [Exact unchanged questions and calendar windows](questions.md)
