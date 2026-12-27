# Qwen4 oQ6e

Exact model ID: `Qwen4-35B-A3B-oQ6e-mtp`.

**Combined score:** 23/30 (23/30 verified) · **Total E2E:** 44:29 (89.0s avg/task) · **Avg TTFT/req:** 3.45s (1st turn: 1.69s) · **Throughput:** 307.04 in / 44.10 out tok/s · **Tokens/task:** 35,862 read (6,916 uncached), 2,809 generated.

[Summary and matrix](../README.md) · [Exact questions](../docs/questions.md) · [Scoring](../docs/methodology.md#scoring)

Collected December 26, 2026 with Pi 1.10.0 on the same Apple M1 Max 64 GB host. See [December 2026 3-model addition](../docs/dec2026-3models.md).

[Recorded Hugging Face model](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp)

## Trial 1 failures

- [Q04: Frigate configuration](#q04-trial-1) ([question prompt](../docs/questions.md#q04)) — FAIL; 1/2; 90.31s.
- [Q07: Backup optimization](#q07-trial-1) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 149.87s.
- [Q08: Camera cross-check](#q08-trial-1) ([question prompt](../docs/questions.md#q08)) — FAIL; 1/2; 225.02s.

## Trial 2 failures

- [Q07: Backup optimization](#q07-trial-2) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 61.92s.
- [Q08: Camera cross-check](#q08-trial-2) ([question prompt](../docs/questions.md#q08)) — FAIL; 0/2; 156.03s.
- [Q09: Frigate log analysis](#q09-trial-2) ([question prompt](../docs/questions.md#q09)) — FAIL; 1/2; 207.75s.

## Trial 3 failures

- [Q07: Backup optimization](#q07-trial-3) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 114.63s.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **65.77s** · checks **7/7**.

Input 318.82 tok/s · output 45.38 tok/s · avg TTFT/req 4.28s (1st turn 4.60s) · 6 model requests.

Tokens read: 36,906 (8,181 uncached) · tokens generated: 1,708 (681 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_large_files"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **41.53s** · checks **7/7**.

Input 281.48 tok/s · output 43.05 tok/s · avg TTFT/req 4.66s (1st turn 1.35s) · 4 model requests.

Tokens read: 17,983 (5,244 uncached) · tokens generated: 871 (313 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_large_files"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **50.88s** · checks **7/7**.

Input 449.81 tok/s · output 67.58 tok/s · avg TTFT/req 2.60s (1st turn 0.84s) · 6 model requests.

Tokens read: 35,376 (7,008 uncached) · tokens generated: 2,253 (1,234 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_large_files"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**PASS** · correctness **2/2** · E2E **134.59s** · checks **8/8**.

Input 315.90 tok/s · output 39.77 tok/s · avg TTFT/req 3.79s (1st turn 4.13s) · 7 model requests.

Tokens read: 37,079 (8,384 uncached) · tokens generated: 4,223 (1,972 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_duplicates"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**PASS** · correctness **2/2** · E2E **51.48s** · checks **8/8**.

Input 302.99 tok/s · output 44.07 tok/s · avg TTFT/req 3.34s (1st turn 1.28s) · 5 model requests.

Tokens read: 24,731 (5,060 uncached) · tokens generated: 1,434 (206 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_duplicates"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**PASS** · correctness **2/2** · E2E **25.35s** · checks **8/8**.

Input 379.68 tok/s · output 70.98 tok/s · avg TTFT/req 1.74s (1st turn 0.90s) · 4 model requests.

Tokens read: 11,896 (2,635 uncached) · tokens generated: 1,240 (210 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_duplicates"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**PASS** · correctness **2/2** · E2E **45.51s** · checks **19/19**.

Input 260.22 tok/s · output 41.66 tok/s · avg TTFT/req 2.86s (1st turn 5.13s) · 5 model requests.

Tokens read: 14,974 (3,716 uncached) · tokens generated: 1,172 (428 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "ha_basement_idle"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**PASS** · correctness **2/2** · E2E **54.63s** · checks **19/19**.

Input 297.24 tok/s · output 44.79 tok/s · avg TTFT/req 2.68s (1st turn 1.27s) · 5 model requests.

Tokens read: 17,109 (3,983 uncached) · tokens generated: 1,758 (1,063 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "ha_basement_idle"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **28.36s** · checks **19/19**.

Input 370.47 tok/s · output 69.74 tok/s · avg TTFT/req 1.58s (1st turn 1.01s) · 5 model requests.

Tokens read: 15,611 (2,923 uncached) · tokens generated: 1,362 (731 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "ha_basement_idle"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**FAIL** · correctness **1/2** · E2E **90.31s** · checks **18/19**.

Input 296.80 tok/s · output 40.45 tok/s · avg TTFT/req 6.93s (1st turn 1.36s) · 5 model requests.

Tokens read: 28,492 (10,284 uncached) · tokens generated: 2,177 (1,124 thinking).

detector_types: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct detector_types

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_recording"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**PASS** · correctness **2/2** · E2E **90.08s** · checks **19/19**.

Input 315.31 tok/s · output 42.75 tok/s · avg TTFT/req 5.62s (1st turn 1.65s) · 6 model requests.

Tokens read: 40,731 (10,629 uncached) · tokens generated: 2,276 (1,091 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_recording"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**PASS** · correctness **2/2** · E2E **75.02s** · checks **19/19**.

Input 469.19 tok/s · output 58.37 tok/s · avg TTFT/req 3.38s (1st turn 1.07s) · 7 model requests.

Tokens read: 44,798 (11,087 uncached) · tokens generated: 2,935 (1,277 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_recording"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **38.43s** · checks **10/10**.

Input 269.66 tok/s · output 39.89 tok/s · avg TTFT/req 2.62s (1st turn 1.31s) · 5 model requests.

Tokens read: 16,813 (3,538 uncached) · tokens generated: 888 (83 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_drive_storage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **34.44s** · checks **10/10**.

Input 287.37 tok/s · output 42.30 tok/s · avg TTFT/req 2.83s (1st turn 1.43s) · 4 model requests.

Tokens read: 13,294 (3,253 uncached) · tokens generated: 846 (102 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_drive_storage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **39.63s** · checks **10/10**.

Input 255.28 tok/s · output 39.87 tok/s · avg TTFT/req 3.41s (1st turn 1.23s) · 4 model requests.

Tokens read: 13,652 (3,482 uncached) · tokens generated: 852 (115 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_drive_storage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**PASS** · correctness **2/2** · E2E **47.49s** · checks **8/8**.

Input 247.38 tok/s · output 43.30 tok/s · avg TTFT/req 2.83s (1st turn 1.71s) · 5 model requests.

Tokens read: 15,513 (3,498 uncached) · tokens generated: 1,286 (260 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **44.46s** · checks **8/8**.

Input 292.88 tok/s · output 42.23 tok/s · avg TTFT/req 2.59s (1st turn 1.22s) · 5 model requests.

Tokens read: 17,310 (3,787 uncached) · tokens generated: 1,188 (249 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**PASS** · correctness **2/2** · E2E **50.74s** · checks **8/8**.

Input 243.97 tok/s · output 43.63 tok/s · avg TTFT/req 2.41s (1st turn 1.39s) · 5 model requests.

Tokens read: 15,837 (2,935 uncached) · tokens generated: 1,568 (599 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_calendar_conflicts"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**FAIL** · correctness **1/2** · E2E **149.87s** · checks **8/11**.

Input 274.68 tok/s · output 40.08 tok/s · avg TTFT/req 6.85s (1st turn 1.49s) · 6 model requests.

Tokens read: 49,630 (11,295 uncached) · tokens generated: 4,282 (2,286 thinking).

The required complete CSV did not match its source-grounded contract. candidate_count: incorrect value. candidate_total_bytes: incorrect value.

Failed checks:

- complete source-grounded candidate CSV
- correct candidate_count
- correct candidate_total_bytes

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_backup_budget"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**FAIL** · correctness **1/2** · E2E **61.92s** · checks **10/11**.

Input 287.38 tok/s · output 36.26 tok/s · avg TTFT/req 4.09s (1st turn 1.50s) · 5 model requests.

Tokens read: 26,861 (5,874 uncached) · tokens generated: 1,444 (176 thinking).

The required complete CSV did not match its source-grounded contract.

Failed checks:

- complete source-grounded candidate CSV

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_backup_budget"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**FAIL** · correctness **1/2** · E2E **114.63s** · checks **10/11**.

Input 479.93 tok/s · output 63.04 tok/s · avg TTFT/req 3.50s (1st turn 0.98s) · 6 model requests.

Tokens read: 47,933 (10,069 uncached) · tokens generated: 5,753 (3,723 thinking).

The required complete CSV did not match its source-grounded contract.

Failed checks:

- complete source-grounded candidate CSV

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "mac_backup_budget"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**FAIL** · correctness **1/2** · E2E **225.02s** · checks **10/11**.

Input 257.08 tok/s · output 40.77 tok/s · avg TTFT/req 3.02s (1st turn 1.65s) · 12 model requests.

Tokens read: 80,289 (9,309 uncached) · tokens generated: 7,514 (4,515 thinking).

unreferenced_frigate_cameras: one or more nested values/order differ; see exact expected/actual evidence. Completion error: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- correct unreferenced_frigate_cameras

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**FAIL** · correctness **0/2** · E2E **156.03s** · checks **3/11**.

Input 279.05 tok/s · output 38.88 tok/s · avg TTFT/req 2.90s (1st turn 1.50s) · 12 model requests.

Tokens read: 70,552 (9,708 uncached) · tokens generated: 4,559 (2,376 thinking).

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

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**PASS** · correctness **2/2** · E2E **103.62s** · checks **11/11**.

Input 363.52 tok/s · output 53.59 tok/s · avg TTFT/req 2.25s (1st turn 1.22s) · 10 model requests.

Tokens read: 53,434 (8,161 uncached) · tokens generated: 4,237 (1,240 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "home_camera_crosscheck"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**PASS** · correctness **2/2** · E2E **133.71s** · checks **15/15**.

Input 305.70 tok/s · output 42.82 tok/s · avg TTFT/req 3.07s (1st turn 1.40s) · 8 model requests.

Tokens read: 44,159 (7,511 uncached) · tokens generated: 4,578 (2,523 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_log_triage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **207.75s** · checks **14/15**.

Input 272.75 tok/s · output 37.97 tok/s · avg TTFT/req 4.86s (1st turn 1.61s) · 9 model requests.

Tokens read: 73,362 (11,941 uncached) · tokens generated: 6,107 (3,852 thinking).

busiest_error_minute: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct busiest_error_minute

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_log_triage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**PASS** · correctness **2/2** · E2E **119.66s** · checks **15/15**.

Input 375.53 tok/s · output 46.40 tok/s · avg TTFT/req 2.63s (1st turn 1.28s) · 9 model requests.

Tokens read: 63,698 (8,885 uncached) · tokens generated: 4,371 (2,010 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "frigate_log_triage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**PASS** · correctness **2/2** · E2E **122.74s** · checks **11/11**.

Input 281.36 tok/s · output 41.26 tok/s · avg TTFT/req 3.05s (1st turn 1.66s) · 10 model requests.

Tokens read: 58,283 (8,573 uncached) · tokens generated: 3,592 (857 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **145.74s** · checks **11/11**.

Input 262.59 tok/s · output 41.70 tok/s · avg TTFT/req 4.28s (1st turn 1.58s) · 8 model requests.

Tokens read: 44,548 (8,986 uncached) · tokens generated: 4,440 (2,051 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**PASS** · correctness **2/2** · E2E **120.08s** · checks **11/11**.

Input 266.82 tok/s · output 38.28 tok/s · avg TTFT/req 3.53s (1st turn 2.02s) · 8 model requests.

Tokens read: 45,020 (7,535 uncached) · tokens generated: 3,361 (1,507 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen4-35B-A3B-oQ6e-mtp"`, `task == "gws_meeting_slots"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
