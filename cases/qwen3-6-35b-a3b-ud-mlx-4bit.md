# Qwen3.6 UD

Exact model ID: `Qwen3.6-35B-A3B-UD-MLX-4bit`.

**Combined score:** 19/30 (19/30 verified) · **Total E2E:** 53:55 (107.8s avg/task) · **Avg TTFT/req:** 3.35s (1st turn: 3.25s) · **Throughput:** 416.16 in / 45.82 out tok/s · **Tokens/task:** 50,484 read (10,002 uncached), 3,166 generated.

[Summary and matrix](../README.md) · [Exact questions](../docs/questions.md) · [Scoring](../docs/methodology.md#scoring)

## Trial 1 failures

- [Q04: Frigate configuration](#q04-trial-1) ([question prompt](../docs/questions.md#q04)) — FAIL; 0/2; 105.45s.
- [Q06: Calendar conflicts](#q06-trial-1) ([question prompt](../docs/questions.md#q06)) — FAIL; 0/2; 106.47s.
- [Q07: Backup optimization](#q07-trial-1) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 94.10s.
- [Q08: Camera cross-check](#q08-trial-1) ([question prompt](../docs/questions.md#q08)) — FAIL; 1/2; 130.72s.
- [Q10: Meeting availability](#q10-trial-1) ([question prompt](../docs/questions.md#q10)) — FAIL; 0/2; 163.63s.

## Trial 2 failures

- [Q07: Backup optimization](#q07-trial-2) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 122.37s.
- [Q08: Camera cross-check](#q08-trial-2) ([question prompt](../docs/questions.md#q08)) — FAIL; 0/2; 49.69s.

## Trial 3 failures

- [Q06: Calendar conflicts](#q06-trial-3) ([question prompt](../docs/questions.md#q06)) — FAIL; 0/2; 144.36s.
- [Q07: Backup optimization](#q07-trial-3) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 160.56s.
- [Q08: Camera cross-check](#q08-trial-3) ([question prompt](../docs/questions.md#q08)) — FAIL; 1/2; 185.20s.
- [Q10: Meeting availability](#q10-trial-3) ([question prompt](../docs/questions.md#q10)) — FAIL; 0/2; 159.54s.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **51.63s** · checks **7/7**.

Input 474.68 tok/s · output 52.48 tok/s · avg TTFT/req 2.32s (1st turn 3.10s) · 6 model requests.

Tokens read: 23,738 (6,617 uncached) · tokens generated: 1,895 (440 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **29.41s** · checks **7/7**.

Input 554.55 tok/s · output 55.57 tok/s · avg TTFT/req 1.79s (1st turn 2.68s) · 4 model requests.

Tokens read: 12,381 (3,965 uncached) · tokens generated: 1,143 (310 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **84.08s** · checks **7/7**.

Input 369.10 tok/s · output 39.00 tok/s · avg TTFT/req 5.31s (1st turn 4.19s) · 7 model requests.

Tokens read: 56,657 (13,723 uncached) · tokens generated: 1,730 (332 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**PASS** · correctness **2/2** · E2E **44.61s** · checks **8/8**.

Input 489.47 tok/s · output 54.08 tok/s · avg TTFT/req 2.90s (1st turn 3.00s) · 4 model requests.

Tokens read: 15,835 (5,673 uncached) · tokens generated: 1,696 (185 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**PASS** · correctness **2/2** · E2E **117.46s** · checks **8/8**.

Input 485.82 tok/s · output 54.57 tok/s · avg TTFT/req 3.72s (1st turn 2.60s) · 8 model requests.

Tokens read: 74,145 (14,463 uncached) · tokens generated: 4,690 (1,861 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**PASS** · correctness **2/2** · E2E **77.07s** · checks **8/8**.

Input 380.34 tok/s · output 37.80 tok/s · avg TTFT/req 6.28s (1st turn 3.54s) · 5 model requests.

Tokens read: 34,821 (11,939 uncached) · tokens generated: 1,666 (334 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**PASS** · correctness **2/2** · E2E **38.51s** · checks **19/19**.

Input 509.91 tok/s · output 51.83 tok/s · avg TTFT/req 2.19s (1st turn 2.88s) · 4 model requests.

Tokens read: 13,061 (4,477 uncached) · tokens generated: 1,470 (752 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**PASS** · correctness **2/2** · E2E **38.40s** · checks **19/19**.

Input 589.95 tok/s · output 56.98 tok/s · avg TTFT/req 1.94s (1st turn 2.60s) · 4 model requests.

Tokens read: 13,262 (4,578 uncached) · tokens generated: 1,632 (798 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **62.90s** · checks **19/19**.

Input 433.01 tok/s · output 36.72 tok/s · avg TTFT/req 2.24s (1st turn 3.77s) · 5 model requests.

Tokens read: 16,311 (4,854 uncached) · tokens generated: 1,823 (975 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**FAIL** · correctness **0/2** · E2E **105.45s** · checks **2/19**.

Input 572.40 tok/s · output 51.42 tok/s · avg TTFT/req 2.35s (1st turn 3.06s) · 3 model requests.

Tokens read: 4,615 (2,696 uncached) · tokens generated: 218 (57 thinking).

Read the real configuration, then ended with an unrecoverable tool-call decoding error before delivering answer.json. This is a tool protocol/completion failure; absent output does not establish that each missing fact was reasoned incorrectly.

Completion error:

```text
Model output contains an unrecoverable tool call. Previously delivered tool calls must not be executed again on retry.
```

Failed checks:

- answer.json is an object
- correct detector_types
- correct model_file
- correct model_type
- correct model_width
- correct model_height
- correct label_overrides
- correct tracked_label_count
- correct global_record_enabled
- correct continuous_retention_days
- correct motion_retention_days
- correct detection_explicitly_disabled
- correct recording_disabled_effective
- correct recording_inherits_global
- correct separate_detect_record_cameras
- correct fps_by_camera
- correct phone_camera_inputs

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**PASS** · correctness **2/2** · E2E **114.40s** · checks **19/19**.

Input 491.14 tok/s · output 53.46 tok/s · avg TTFT/req 4.29s (1st turn 2.67s) · 6 model requests.

Tokens read: 51,366 (12,632 uncached) · tokens generated: 4,591 (1,162 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**PASS** · correctness **2/2** · E2E **129.99s** · checks **19/19**.

Input 359.45 tok/s · output 35.48 tok/s · avg TTFT/req 5.54s (1st turn 3.79s) · 6 model requests.

Tokens read: 39,631 (11,948 uncached) · tokens generated: 3,351 (1,423 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **56.77s** · checks **10/10**.

Input 454.77 tok/s · output 50.79 tok/s · avg TTFT/req 1.93s (1st turn 3.34s) · 7 model requests.

Tokens read: 26,414 (6,153 uncached) · tokens generated: 2,060 (620 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **107.12s** · checks **10/10**.

Input 467.72 tok/s · output 54.24 tok/s · avg TTFT/req 1.69s (1st turn 2.67s) · 9 model requests.

Tokens read: 42,856 (7,128 uncached) · tokens generated: 2,321 (697 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **86.33s** · checks **10/10**.

Input 374.44 tok/s · output 37.48 tok/s · avg TTFT/req 2.10s (1st turn 3.68s) · 9 model requests.

Tokens read: 35,617 (7,062 uncached) · tokens generated: 2,366 (656 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**FAIL** · correctness **0/2** · E2E **106.47s** · checks **3/8**.

Input 578.92 tok/s · output 54.03 tok/s · avg TTFT/req 2.33s (1st turn 3.03s) · 3 model requests.

Tokens read: 4,623 (2,692 uncached) · tokens generated: 369 (142 thinking).

Read the actual Calendar data, then hit an unrecoverable tool-call decoding error before delivering answer.json. Missing output, rather than a demonstrated incorrect schedule calculation.

Completion error:

```text
Model output contains an unrecoverable tool call. Previously delivered tool calls must not be executed again on retry.
```

Failed checks:

- answer.json is an object
- correct all_day_count
- correct timed_count
- correct first_five_timed
- correct conflicting_pairs

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **128.43s** · checks **8/8**.

Input 506.77 tok/s · output 54.97 tok/s · avg TTFT/req 3.88s (1st turn 2.87s) · 7 model requests.

Tokens read: 57,144 (13,779 uncached) · tokens generated: 5,349 (1,388 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**FAIL** · correctness **0/2** · E2E **144.36s** · checks **3/8**.

Input 450.00 tok/s · output 38.02 tok/s · avg TTFT/req 2.99s (1st turn 3.98s) · 3 model requests.

Tokens read: 4,621 (2,691 uncached) · tokens generated: 346 (147 thinking).

No valid required answer.json was delivered. Missing value checks are undelivered output, not independently demonstrated factual errors. Model output contains an unrecoverable tool call. Previously delivered tool calls must not be executed again on retry.

Completion error:

```text
Model output contains an unrecoverable tool call. Previously delivered tool calls must not be executed again on retry.
```

Failed checks:

- answer.json is an object
- correct all_day_count
- correct timed_count
- correct first_five_timed
- correct conflicting_pairs

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**FAIL** · correctness **1/2** · E2E **94.10s** · checks **10/11**.

Input 474.09 tok/s · output 50.38 tok/s · avg TTFT/req 3.03s (1st turn 3.13s) · 7 model requests.

Tokens read: 45,977 (10,046 uncached) · tokens generated: 3,555 (872 thinking).

The submission failed the checks listed below.

Failed checks:

- complete source-grounded candidate CSV

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**FAIL** · correctness **1/2** · E2E **122.37s** · checks **8/11**.

Input 508.47 tok/s · output 54.46 tok/s · avg TTFT/req 4.29s (1st turn 2.68s) · 6 model requests.

Tokens read: 51,022 (13,093 uncached) · tokens generated: 5,145 (2,486 thinking).

The submission failed the checks listed below.

Failed checks:

- complete source-grounded candidate CSV
- correct candidate_count
- correct candidate_total_bytes

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**FAIL** · correctness **1/2** · E2E **160.56s** · checks **10/11**.

Input 372.39 tok/s · output 36.48 tok/s · avg TTFT/req 3.46s (1st turn 3.88s) · 9 model requests.

Tokens read: 71,065 (11,585 uncached) · tokens generated: 4,604 (2,083 thinking).

The required complete CSV did not match its source-grounded contract.

Failed checks:

- complete source-grounded candidate CSV

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**FAIL** · correctness **1/2** · E2E **130.72s** · checks **10/11**.

Input 422.50 tok/s · output 47.56 tok/s · avg TTFT/req 5.21s (1st turn 3.18s) · 9 model requests.

Tokens read: 80,205 (19,828 uncached) · tokens generated: 3,886 (1,493 thinking).

The submission failed the checks listed below.

Failed checks:

- correct automations

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**FAIL** · correctness **0/2** · E2E **49.69s** · checks **3/11**.

Input 451.41 tok/s · output 55.18 tok/s · avg TTFT/req 1.54s (1st turn 2.95s) · 12 model requests.

Tokens read: 55,427 (8,342 uncached) · tokens generated: 1,582 (239 thinking).

No valid answer.json was delivered; missing value checks indicate undelivered work, not independent factual errors.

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

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**FAIL** · correctness **1/2** · E2E **185.20s** · checks **10/11**.

Input 331.96 tok/s · output 36.23 tok/s · avg TTFT/req 6.89s (1st turn 3.82s) · 9 model requests.

Tokens read: 95,341 (20,585 uncached) · tokens generated: 4,328 (1,529 thinking).

automations: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct automations

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**PASS** · correctness **2/2** · E2E **110.55s** · checks **15/15**.

Input 404.45 tok/s · output 47.84 tok/s · avg TTFT/req 3.12s (1st turn 3.65s) · 8 model requests.

Tokens read: 63,233 (10,083 uncached) · tokens generated: 3,995 (1,060 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**PASS** · correctness **2/2** · E2E **134.04s** · checks **15/15**.

Input 403.00 tok/s · output 50.97 tok/s · avg TTFT/req 4.03s (1st turn 2.75s) · 11 model requests.

Tokens read: 115,963 (17,869 uncached) · tokens generated: 4,444 (1,438 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**PASS** · correctness **2/2** · E2E **176.02s** · checks **15/15**.

Input 343.83 tok/s · output 36.52 tok/s · avg TTFT/req 4.23s (1st turn 4.32s) · 11 model requests.

Tokens read: 122,362 (16,002 uncached) · tokens generated: 4,609 (1,115 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**FAIL** · correctness **0/2** · E2E **163.63s** · checks **4/11**.

Input 383.13 tok/s · output 46.71 tok/s · avg TTFT/req 2.27s (1st turn 2.96s) · 12 model requests.

Tokens read: 86,565 (10,425 uncached) · tokens generated: 6,075 (540 thinking).

No valid answer.json was delivered; missing value checks indicate undelivered work, not independent factual errors.

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- answer.json is an object
- actual successful Python script invocation
- correct timezone
- correct meeting_minutes
- correct days
- correct total_free_minutes
- correct first_three_meetings

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **225.45s** · checks **11/11**.

Input 402.91 tok/s · output 50.10 tok/s · avg TTFT/req 3.18s (1st turn 2.95s) · 12 model requests.

Tokens read: 109,535 (15,391 uncached) · tokens generated: 9,182 (3,757 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**FAIL** · correctness **0/2** · E2E **159.54s** · checks **4/11**.

Input 368.47 tok/s · output 37.85 tok/s · avg TTFT/req 2.20s (1st turn 3.65s) · 12 model requests.

Tokens read: 90,734 (9,735 uncached) · tokens generated: 4,854 (1,702 thinking).

No valid required answer.json was delivered. Missing value checks are undelivered output, not independently demonstrated factual errors. 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- answer.json is an object
- actual successful Python script invocation
- correct timezone
- correct meeting_minutes
- correct days
- correct total_free_minutes
- correct first_three_meetings

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Qwen3.6-35B-A3B-UD-MLX-4bit"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
