# Qwen4 oQ4e

Exact model ID: `Qwen4-35B-A3B-oQ4e-mtp`.

**Combined score:** 22/30 (23/30 verified) · **Total E2E:** 36:17 (72.6s avg/task) · **Avg TTFT/req:** 3.08s (1st turn: 1.34s) · **Throughput:** 369.89 in / 52.25 out tok/s · **Tokens/task:** 35,177 read (7,243 uncached), 2,656 generated.

[Summary and matrix](../README.md) · [Exact questions](../docs/questions.md) · [Scoring](../docs/methodology.md#scoring)

Collected December 26, 2026 with Pi 1.10.0 on the same Apple M1 Max 64 GB host. See [December 2026 3-model addition](../docs/dec2026-3models.md).

[Recorded Hugging Face model](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp)

## Trial 1 failures

- [Q04: Frigate configuration](#q04-trial-1) ([question prompt](../docs/questions.md#q04)) — FAIL; 1/2; 68.87s.
- [Q07: Backup optimization](#q07-trial-1) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 84.11s.
- [Q08: Camera cross-check](#q08-trial-1) ([question prompt](../docs/questions.md#q08)) — FAIL; 1/2; 162.71s.
- [Q09: Frigate log analysis](#q09-trial-1) ([question prompt](../docs/questions.md#q09)) — FAIL; 1/2; 83.80s.

## Trial 2 failures

- [Q08: Camera cross-check](#q08-trial-2) ([question prompt](../docs/questions.md#q08)) — VERIFIED; completion failed; 2/2; 146.46s.

## Trial 3 failures

- [Q04: Frigate configuration](#q04-trial-3) ([question prompt](../docs/questions.md#q04)) — FAIL; 1/2; 65.69s.
- [Q07: Backup optimization](#q07-trial-3) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 54.71s.
- [Q09: Frigate log analysis](#q09-trial-3) ([question prompt](../docs/questions.md#q09)) — FAIL; 1/2; 105.41s.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **24.37s** · checks **7/7**.

Input 451.45 tok/s · output 60.69 tok/s · avg TTFT/req 4.37s (1st turn 3.13s) · 3 model requests.

Tokens read: 12,276 (5,914 uncached) · tokens generated: 619 (81 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_large_files"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **32.33s** · checks **7/7**.

Input 287.36 tok/s · output 48.29 tok/s · avg TTFT/req 2.59s (1st turn 1.07s) · 4 model requests.

Tokens read: 12,895 (2,977 uncached) · tokens generated: 974 (181 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_large_files"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **33.44s** · checks **7/7**.

Input 395.99 tok/s · output 59.68 tok/s · avg TTFT/req 3.05s (1st turn 0.87s) · 4 model requests.

Tokens read: 19,033 (4,835 uncached) · tokens generated: 1,202 (501 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_large_files"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**PASS** · correctness **2/2** · E2E **42.47s** · checks **8/8**.

Input 465.43 tok/s · output 63.66 tok/s · avg TTFT/req 3.01s (1st turn 3.00s) · 5 model requests.

Tokens read: 24,568 (7,014 uncached) · tokens generated: 1,692 (404 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_duplicates"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**PASS** · correctness **2/2** · E2E **44.58s** · checks **8/8**.

Input 372.71 tok/s · output 51.39 tok/s · avg TTFT/req 3.33s (1st turn 0.88s) · 4 model requests.

Tokens read: 18,623 (4,957 uncached) · tokens generated: 1,512 (446 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_duplicates"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**PASS** · correctness **2/2** · E2E **43.43s** · checks **8/8**.

Input 445.21 tok/s · output 56.79 tok/s · avg TTFT/req 2.27s (1st turn 1.14s) · 5 model requests.

Tokens read: 22,374 (5,062 uncached) · tokens generated: 1,735 (346 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_duplicates"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**PASS** · correctness **2/2** · E2E **25.28s** · checks **19/19**.

Input 446.50 tok/s · output 60.72 tok/s · avg TTFT/req 1.80s (1st turn 2.94s) · 5 model requests.

Tokens read: 15,212 (4,023 uncached) · tokens generated: 889 (355 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "ha_basement_idle"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**PASS** · correctness **2/2** · E2E **32.36s** · checks **19/19**.

Input 319.03 tok/s · output 55.92 tok/s · avg TTFT/req 2.07s (1st turn 1.33s) · 5 model requests.

Tokens read: 16,233 (3,302 uncached) · tokens generated: 1,161 (578 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "ha_basement_idle"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **26.36s** · checks **19/19**.

Input 385.92 tok/s · output 62.86 tok/s · avg TTFT/req 1.38s (1st turn 0.82s) · 5 model requests.

Tokens read: 15,324 (2,659 uncached) · tokens generated: 1,129 (464 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "ha_basement_idle"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**FAIL** · correctness **1/2** · E2E **68.87s** · checks **18/19**.

Input 440.76 tok/s · output 55.35 tok/s · avg TTFT/req 4.00s (1st turn 0.85s) · 6 model requests.

Tokens read: 40,306 (10,587 uncached) · tokens generated: 2,412 (1,167 thinking).

detector_types: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct detector_types

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_recording"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**PASS** · correctness **2/2** · E2E **83.93s** · checks **19/19**.

Input 352.18 tok/s · output 53.77 tok/s · avg TTFT/req 3.24s (1st turn 1.10s) · 8 model requests.

Tokens read: 40,329 (9,139 uncached) · tokens generated: 3,051 (1,582 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_recording"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**FAIL** · correctness **1/2** · E2E **65.69s** · checks **18/19**.

Input 494.08 tok/s · output 62.69 tok/s · avg TTFT/req 3.63s (1st turn 0.84s) · 6 model requests.

Tokens read: 41,907 (10,761 uncached) · tokens generated: 2,621 (1,325 thinking).

detector_types: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct detector_types

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_recording"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **32.45s** · checks **10/10**.

Input 378.81 tok/s · output 59.81 tok/s · avg TTFT/req 2.36s (1st turn 1.20s) · 5 model requests.

Tokens read: 19,632 (4,470 uncached) · tokens generated: 1,052 (207 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_drive_storage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **28.36s** · checks **10/10**.

Input 373.38 tok/s · output 46.74 tok/s · avg TTFT/req 2.16s (1st turn 0.92s) · 4 model requests.

Tokens read: 13,266 (3,226 uncached) · tokens generated: 753 (103 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_drive_storage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **56.59s** · checks **10/10**.

Input 295.63 tok/s · output 52.45 tok/s · avg TTFT/req 2.00s (1st turn 1.83s) · 8 model requests.

Tokens read: 29,386 (4,736 uncached) · tokens generated: 1,779 (671 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_drive_storage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**PASS** · correctness **2/2** · E2E **38.45s** · checks **8/8**.

Input 320.84 tok/s · output 51.61 tok/s · avg TTFT/req 2.15s (1st turn 1.01s) · 5 model requests.

Tokens read: 17,191 (3,449 uncached) · tokens generated: 1,331 (465 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **71.84s** · checks **8/8**.

Input 371.87 tok/s · output 45.64 tok/s · avg TTFT/req 11.82s (1st turn 0.94s) · 4 model requests.

Tokens read: 40,726 (17,582 uncached) · tokens generated: 1,009 (204 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**PASS** · correctness **2/2** · E2E **89.27s** · checks **8/8**.

Input 401.28 tok/s · output 45.80 tok/s · avg TTFT/req 6.12s (1st turn 1.33s) · 6 model requests.

Tokens read: 41,527 (14,747 uncached) · tokens generated: 2,241 (577 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**FAIL** · correctness **1/2** · E2E **84.11s** · checks **10/11**.

Input 332.97 tok/s · output 54.18 tok/s · avg TTFT/req 2.24s (1st turn 0.97s) · 7 model requests.

Tokens read: 31,944 (5,211 uncached) · tokens generated: 3,613 (841 thinking).

The required complete CSV did not match its source-grounded contract.

Failed checks:

- complete source-grounded candidate CSV

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_backup_budget"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**PASS** · correctness **2/2** · E2E **73.74s** · checks **11/11**.

Input 325.79 tok/s · output 44.66 tok/s · avg TTFT/req 3.49s (1st turn 1.20s) · 6 model requests.

Tokens read: 37,484 (6,822 uncached) · tokens generated: 2,259 (519 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_backup_budget"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**FAIL** · correctness **1/2** · E2E **54.71s** · checks **8/11**.

Input 478.90 tok/s · output 68.00 tok/s · avg TTFT/req 2.20s (1st turn 0.88s) · 6 model requests.

Tokens read: 31,672 (6,331 uncached) · tokens generated: 2,741 (740 thinking).

The required complete CSV did not match its source-grounded contract. candidate_count: incorrect value. candidate_total_bytes: incorrect value.

Failed checks:

- complete source-grounded candidate CSV
- correct candidate_count
- correct candidate_total_bytes

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "mac_backup_budget"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**FAIL** · correctness **1/2** · E2E **162.71s** · checks **9/11**.

Input 344.79 tok/s · output 51.90 tok/s · avg TTFT/req 3.08s (1st turn 1.24s) · 12 model requests.

Tokens read: 91,880 (12,733 uncached) · tokens generated: 6,360 (3,600 thinking).

referenced_camera_names: one or more nested values/order differ; see exact expected/actual evidence. unreferenced_frigate_cameras: one or more nested values/order differ; see exact expected/actual evidence. Completion error: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- correct referenced_camera_names
- correct unreferenced_frigate_cameras

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**VERIFIED; completion failed** · correctness **2/2** · E2E **146.46s** · checks **11/11**.

Input 311.36 tok/s · output 49.43 tok/s · avg TTFT/req 2.27s (1st turn 1.25s) · 12 model requests.

Tokens read: 63,052 (8,494 uncached) · tokens generated: 5,769 (2,590 thinking).

All required values, artifacts and source/program checks passed; normal completion failed: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**PASS** · correctness **2/2** · E2E **131.68s** · checks **11/11**.

Input 405.04 tok/s · output 59.55 tok/s · avg TTFT/req 2.26s (1st turn 1.16s) · 11 model requests.

Tokens read: 81,185 (10,049 uncached) · tokens generated: 6,249 (3,072 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **83.80s** · checks **14/15**.

Input 333.51 tok/s · output 50.44 tok/s · avg TTFT/req 3.00s (1st turn 1.38s) · 7 model requests.

Tokens read: 37,322 (6,997 uncached) · tokens generated: 3,091 (1,253 thinking).

busiest_error_minute: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct busiest_error_minute

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_log_triage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**PASS** · correctness **2/2** · E2E **148.44s** · checks **15/15**.

Input 306.69 tok/s · output 42.56 tok/s · avg TTFT/req 3.06s (1st turn 1.34s) · 10 model requests.

Tokens read: 70,615 (9,394 uncached) · tokens generated: 4,918 (2,584 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_log_triage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **105.41s** · checks **14/15**.

Input 383.99 tok/s · output 58.19 tok/s · avg TTFT/req 2.43s (1st turn 1.20s) · 10 model requests.

Tokens read: 71,094 (9,327 uncached) · tokens generated: 4,659 (2,512 thinking).

busiest_error_minute: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct busiest_error_minute

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "frigate_log_triage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**PASS** · correctness **2/2** · E2E **107.35s** · checks **11/11**.

Input 336.19 tok/s · output 48.15 tok/s · avg TTFT/req 4.37s (1st turn 1.34s) · 5 model requests.

Tokens read: 26,874 (7,339 uncached) · tokens generated: 3,997 (1,745 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **121.20s** · checks **11/11**.

Input 331.46 tok/s · output 48.64 tok/s · avg TTFT/req 3.92s (1st turn 1.39s) · 6 model requests.

Tokens read: 35,510 (7,796 uncached) · tokens generated: 4,621 (2,207 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**PASS** · correctness **2/2** · E2E **117.26s** · checks **11/11**.

Input 323.87 tok/s · output 46.38 tok/s · avg TTFT/req 3.24s (1st turn 1.67s) · 7 model requests.

Tokens read: 35,870 (7,355 uncached) · tokens generated: 4,227 (1,990 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ4e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
