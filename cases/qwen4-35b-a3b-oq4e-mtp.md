# Qwen4 oQ4e

Exact model ID: `Qwen4-35B-A3B-oQ4e-mtp`.

[Summary and matrix](../README.md) · [Scoring](../docs/methodology.md#scoring)

Collected December 26, 2026 with Pi 1.10.0 on the same Apple M1 Max 64 GB host. See [December 2026 3-model addition](../docs/dec2026-3models.md).

[Recorded Hugging Face model](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp)

## Trial 1 failures

- [Q04: Frigate configuration](#q04-trial-1) — FAIL; 1/2; 68.87s.
- [Q07: Backup optimization](#q07-trial-1) — FAIL; 1/2; 84.11s.
- [Q08: Camera cross-check](#q08-trial-1) — FAIL; 1/2; 162.71s.
- [Q09: Frigate log analysis](#q09-trial-1) — FAIL; 1/2; 83.80s.

## Trial 2 failures

- [Q08: Camera cross-check](#q08-trial-2) — VERIFIED; completion failed; 2/2; 146.46s.

## Trial 3 failures

- [Q04: Frigate configuration](#q04-trial-3) — FAIL; 1/2; 65.69s.
- [Q07: Backup optimization](#q07-trial-3) — FAIL; 1/2; 54.71s.
- [Q09: Frigate log analysis](#q09-trial-3) — FAIL; 1/2; 105.41s.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **24.37s** · checks **7/7**.

Input 451.45 tok/s · output 60.69 tok/s · 3 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_large_files"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **32.33s** · checks **7/7**.

Input 287.36 tok/s · output 48.29 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_large_files"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **33.44s** · checks **7/7**.

Input 395.99 tok/s · output 59.68 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_large_files"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**PASS** · correctness **2/2** · E2E **42.47s** · checks **8/8**.

Input 465.43 tok/s · output 63.66 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_duplicates"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**PASS** · correctness **2/2** · E2E **44.58s** · checks **8/8**.

Input 372.71 tok/s · output 51.39 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_duplicates"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**PASS** · correctness **2/2** · E2E **43.43s** · checks **8/8**.

Input 445.21 tok/s · output 56.79 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_duplicates"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**PASS** · correctness **2/2** · E2E **25.28s** · checks **19/19**.

Input 446.50 tok/s · output 60.72 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "ha_basement_idle"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**PASS** · correctness **2/2** · E2E **32.36s** · checks **19/19**.

Input 319.03 tok/s · output 55.92 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "ha_basement_idle"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **26.36s** · checks **19/19**.

Input 385.92 tok/s · output 62.86 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "ha_basement_idle"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**FAIL** · correctness **1/2** · E2E **68.87s** · checks **18/19**.

Input 440.76 tok/s · output 55.35 tok/s · 6 model requests.

detector_types: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct detector_types

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_recording"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**PASS** · correctness **2/2** · E2E **83.93s** · checks **19/19**.

Input 352.18 tok/s · output 53.77 tok/s · 8 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_recording"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**FAIL** · correctness **1/2** · E2E **65.69s** · checks **18/19**.

Input 494.08 tok/s · output 62.69 tok/s · 6 model requests.

detector_types: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct detector_types

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_recording"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **32.45s** · checks **10/10**.

Input 378.81 tok/s · output 59.81 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_drive_storage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **28.36s** · checks **10/10**.

Input 373.38 tok/s · output 46.74 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_drive_storage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **56.59s** · checks **10/10**.

Input 295.63 tok/s · output 52.45 tok/s · 8 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_drive_storage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**PASS** · correctness **2/2** · E2E **38.45s** · checks **8/8**.

Input 320.84 tok/s · output 51.61 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **71.84s** · checks **8/8**.

Input 371.87 tok/s · output 45.64 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**PASS** · correctness **2/2** · E2E **89.27s** · checks **8/8**.

Input 401.28 tok/s · output 45.80 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**FAIL** · correctness **1/2** · E2E **84.11s** · checks **10/11**.

Input 332.97 tok/s · output 54.18 tok/s · 7 model requests.

The required complete CSV did not match its source-grounded contract.

Failed checks:

- complete source-grounded candidate CSV

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_backup_budget"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**PASS** · correctness **2/2** · E2E **73.74s** · checks **11/11**.

Input 325.79 tok/s · output 44.66 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_backup_budget"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**FAIL** · correctness **1/2** · E2E **54.71s** · checks **8/11**.

Input 478.90 tok/s · output 68.00 tok/s · 6 model requests.

The required complete CSV did not match its source-grounded contract. candidate_count: incorrect value. candidate_total_bytes: incorrect value.

Failed checks:

- complete source-grounded candidate CSV
- correct candidate_count
- correct candidate_total_bytes

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_backup_budget"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**FAIL** · correctness **1/2** · E2E **162.71s** · checks **9/11**.

Input 344.79 tok/s · output 51.90 tok/s · 12 model requests.

referenced_camera_names: one or more nested values/order differ; see exact expected/actual evidence. unreferenced_frigate_cameras: one or more nested values/order differ; see exact expected/actual evidence. Completion error: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- correct referenced_camera_names
- correct unreferenced_frigate_cameras

[Exact prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**VERIFIED; completion failed** · correctness **2/2** · E2E **146.46s** · checks **11/11**.

Input 311.36 tok/s · output 49.43 tok/s · 12 model requests.

All required values, artifacts and source/program checks passed; normal completion failed: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

[Exact prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**PASS** · correctness **2/2** · E2E **131.68s** · checks **11/11**.

Input 405.04 tok/s · output 59.55 tok/s · 11 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **83.80s** · checks **14/15**.

Input 333.51 tok/s · output 50.44 tok/s · 7 model requests.

busiest_error_minute: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct busiest_error_minute

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_log_triage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**PASS** · correctness **2/2** · E2E **148.44s** · checks **15/15**.

Input 306.69 tok/s · output 42.56 tok/s · 10 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_log_triage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **105.41s** · checks **14/15**.

Input 383.99 tok/s · output 58.19 tok/s · 10 model requests.

busiest_error_minute: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct busiest_error_minute

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_log_triage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**PASS** · correctness **2/2** · E2E **107.35s** · checks **11/11**.

Input 336.19 tok/s · output 48.15 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **121.20s** · checks **11/11**.

Input 331.46 tok/s · output 48.64 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**PASS** · correctness **2/2** · E2E **117.26s** · checks **11/11**.

Input 323.87 tok/s · output 46.38 tok/s · 7 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
