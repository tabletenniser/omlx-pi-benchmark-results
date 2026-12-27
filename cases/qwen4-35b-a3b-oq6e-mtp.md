# Qwen4 oQ6e

Exact model ID: `Qwen4-35B-A3B-oQ6e-mtp`.

[Summary and matrix](../README.md) · [Scoring](../docs/methodology.md#scoring)

Collected December 26, 2026 with Pi 1.10.0 on the same Apple M1 Max 64 GB host. See [December 2026 3-model addition](../docs/dec2026-3models.md).

[Recorded Hugging Face model](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp)

## Trial 1 failures

- [Q04: Frigate configuration](#q04-trial-1) — FAIL; 1/2; 90.31s.
- [Q07: Backup optimization](#q07-trial-1) — FAIL; 1/2; 149.87s.
- [Q08: Camera cross-check](#q08-trial-1) — FAIL; 1/2; 225.02s.

## Trial 2 failures

- [Q07: Backup optimization](#q07-trial-2) — FAIL; 1/2; 61.92s.
- [Q08: Camera cross-check](#q08-trial-2) — FAIL; 0/2; 156.03s.
- [Q09: Frigate log analysis](#q09-trial-2) — FAIL; 1/2; 207.75s.

## Trial 3 failures

- [Q07: Backup optimization](#q07-trial-3) — FAIL; 1/2; 114.63s.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **65.77s** · checks **7/7**.

Input 318.82 tok/s · output 45.38 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_large_files"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **41.53s** · checks **7/7**.

Input 281.48 tok/s · output 43.05 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_large_files"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **50.88s** · checks **7/7**.

Input 449.81 tok/s · output 67.58 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_large_files"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**PASS** · correctness **2/2** · E2E **134.59s** · checks **8/8**.

Input 315.90 tok/s · output 39.77 tok/s · 7 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_duplicates"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**PASS** · correctness **2/2** · E2E **51.48s** · checks **8/8**.

Input 302.99 tok/s · output 44.07 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_duplicates"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**PASS** · correctness **2/2** · E2E **25.35s** · checks **8/8**.

Input 379.68 tok/s · output 70.98 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_duplicates"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**PASS** · correctness **2/2** · E2E **45.51s** · checks **19/19**.

Input 260.22 tok/s · output 41.66 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "ha_basement_idle"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**PASS** · correctness **2/2** · E2E **54.63s** · checks **19/19**.

Input 297.24 tok/s · output 44.79 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "ha_basement_idle"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **28.36s** · checks **19/19**.

Input 370.47 tok/s · output 69.74 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "ha_basement_idle"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**FAIL** · correctness **1/2** · E2E **90.31s** · checks **18/19**.

Input 296.80 tok/s · output 40.45 tok/s · 5 model requests.

detector_types: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct detector_types

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_recording"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**PASS** · correctness **2/2** · E2E **90.08s** · checks **19/19**.

Input 315.31 tok/s · output 42.75 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_recording"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**PASS** · correctness **2/2** · E2E **75.02s** · checks **19/19**.

Input 469.19 tok/s · output 58.37 tok/s · 7 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_recording"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **38.43s** · checks **10/10**.

Input 269.66 tok/s · output 39.89 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_drive_storage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **34.44s** · checks **10/10**.

Input 287.37 tok/s · output 42.30 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_drive_storage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **39.63s** · checks **10/10**.

Input 255.28 tok/s · output 39.87 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_drive_storage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**PASS** · correctness **2/2** · E2E **47.49s** · checks **8/8**.

Input 247.38 tok/s · output 43.30 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **44.46s** · checks **8/8**.

Input 292.88 tok/s · output 42.23 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**PASS** · correctness **2/2** · E2E **50.74s** · checks **8/8**.

Input 243.97 tok/s · output 43.63 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**FAIL** · correctness **1/2** · E2E **149.87s** · checks **8/11**.

Input 274.68 tok/s · output 40.08 tok/s · 6 model requests.

The required complete CSV did not match its source-grounded contract. candidate_count: incorrect value. candidate_total_bytes: incorrect value.

Failed checks:

- complete source-grounded candidate CSV
- correct candidate_count
- correct candidate_total_bytes

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_backup_budget"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**FAIL** · correctness **1/2** · E2E **61.92s** · checks **10/11**.

Input 287.38 tok/s · output 36.26 tok/s · 5 model requests.

The required complete CSV did not match its source-grounded contract.

Failed checks:

- complete source-grounded candidate CSV

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_backup_budget"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**FAIL** · correctness **1/2** · E2E **114.63s** · checks **10/11**.

Input 479.93 tok/s · output 63.04 tok/s · 6 model requests.

The required complete CSV did not match its source-grounded contract.

Failed checks:

- complete source-grounded candidate CSV

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_backup_budget"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**FAIL** · correctness **1/2** · E2E **225.02s** · checks **10/11**.

Input 257.08 tok/s · output 40.77 tok/s · 12 model requests.

unreferenced_frigate_cameras: one or more nested values/order differ; see exact expected/actual evidence. Completion error: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- correct unreferenced_frigate_cameras

[Exact prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**FAIL** · correctness **0/2** · E2E **156.03s** · checks **3/11**.

Input 279.05 tok/s · output 38.88 tok/s · 12 model requests.

No valid required answer.json was delivered. Missing value checks are undelivered output, not independently demonstrated factual errors. 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- answer.json is an object
- requested Python program saved
- actual successful Python script invocation
- correct automation_count
- correct automations
- correct referenced_camera_names
- correct unknown_camera_names
- correct unreferenced_frigate_cameras

[Exact prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**PASS** · correctness **2/2** · E2E **103.62s** · checks **11/11**.

Input 363.52 tok/s · output 53.59 tok/s · 10 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**PASS** · correctness **2/2** · E2E **133.71s** · checks **15/15**.

Input 305.70 tok/s · output 42.82 tok/s · 8 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_log_triage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **207.75s** · checks **14/15**.

Input 272.75 tok/s · output 37.97 tok/s · 9 model requests.

busiest_error_minute: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct busiest_error_minute

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_log_triage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**PASS** · correctness **2/2** · E2E **119.66s** · checks **15/15**.

Input 375.53 tok/s · output 46.40 tok/s · 9 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_log_triage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**PASS** · correctness **2/2** · E2E **122.74s** · checks **11/11**.

Input 281.36 tok/s · output 41.26 tok/s · 10 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **145.74s** · checks **11/11**.

Input 262.59 tok/s · output 41.70 tok/s · 8 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**PASS** · correctness **2/2** · E2E **120.08s** · checks **11/11**.

Input 266.82 tok/s · output 38.28 tok/s · 8 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
