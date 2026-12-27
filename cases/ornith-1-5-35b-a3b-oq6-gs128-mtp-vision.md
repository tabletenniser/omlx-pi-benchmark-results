# Ruka Ornith oQ6

Exact model ID: `Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision`.

**Combined score:** 17/30 (19/30 verified) · **Total E2E:** 34:15 (68.5s avg/task) · **Avg TTFT/req:** 2.20s (1st turn: 2.33s) · **Throughput:** 549.97 in / 48.95 out tok/s · **Tokens/task:** 43,027 read (8,832 uncached), 2,334 generated.

[Summary and matrix](../README.md) · [Exact questions](../docs/questions.md) · [Scoring](../docs/methodology.md#scoring)

[Recorded Hugging Face model](https://huggingface.co/RukaRat/Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision)

## Trial 1 failures

- [Q02: Exact duplicates](#q02-trial-1) ([question prompt](../docs/questions.md#q02)) — FAIL; 0/2; 54.67s.
- [Q04: Frigate configuration](#q04-trial-1) ([question prompt](../docs/questions.md#q04)) — FAIL; 1/2; 101.51s.
- [Q07: Backup optimization](#q07-trial-1) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 68.82s.
- [Q08: Camera cross-check](#q08-trial-1) ([question prompt](../docs/questions.md#q08)) — VERIFIED; completion failed; 2/2; 106.25s.
- [Q09: Frigate log analysis](#q09-trial-1) ([question prompt](../docs/questions.md#q09)) — FAIL; 1/2; 97.39s.
- [Q10: Meeting availability](#q10-trial-1) ([question prompt](../docs/questions.md#q10)) — FAIL; 0/2; 96.14s.

## Trial 2 failures

- [Q02: Exact duplicates](#q02-trial-2) ([question prompt](../docs/questions.md#q02)) — FAIL; 1/2; 58.65s.
- [Q03: HA basement guards](#q03-trial-2) ([question prompt](../docs/questions.md#q03)) — FAIL; 1/2; 33.39s.
- [Q04: Frigate configuration](#q04-trial-2) ([question prompt](../docs/questions.md#q04)) — FAIL; 1/2; 74.87s.
- [Q08: Camera cross-check](#q08-trial-2) ([question prompt](../docs/questions.md#q08)) — FAIL; 0/2; 80.95s.

## Trial 3 failures

- [Q04: Frigate configuration](#q04-trial-3) ([question prompt](../docs/questions.md#q04)) — FAIL; 1/2; 80.28s.
- [Q08: Camera cross-check](#q08-trial-3) ([question prompt](../docs/questions.md#q08)) — VERIFIED; completion failed; 2/2; 179.81s.
- [Q10: Meeting availability](#q10-trial-3) ([question prompt](../docs/questions.md#q10)) — FAIL; 0/2; 119.21s.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **36.48s** · checks **7/7**.

Input 607.60 tok/s · output 54.54 tok/s · avg TTFT/req 2.30s (1st turn 2.02s) · 6 model requests.

Tokens read: 30,150 (8,391 uncached) · tokens generated: 1,129 (283 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **43.52s** · checks **7/7**.

Input 605.07 tok/s · output 53.69 tok/s · avg TTFT/req 2.40s (1st turn 1.97s) · 6 model requests.

Tokens read: 34,443 (8,719 uncached) · tokens generated: 1,449 (295 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **47.72s** · checks **7/7**.

Input 561.98 tok/s · output 47.06 tok/s · avg TTFT/req 2.46s (1st turn 2.53s) · 5 model requests.

Tokens read: 20,189 (6,918 uncached) · tokens generated: 1,534 (521 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**FAIL** · correctness **0/2** · E2E **54.67s** · checks **2/8**.

Input 622.79 tok/s · output 65.12 tok/s · avg TTFT/req 3.12s (1st turn 2.05s) · 6 model requests.

Tokens read: 37,295 (11,671 uncached) · tokens generated: 2,212 (441 thinking).

Actually executed the hashing program and produced correct JSON and all 42 hash rows under .tmp/dedup. The required answer.json and checksums.csv were missing from the initial task directory. The delivered-artifact verdict remains a failure; the computation itself was correct.

Failed checks:

- answer.json is an object
- complete source-grounded checksums.csv
- correct files_hashed
- correct total_bytes_hashed
- correct duplicate_groups
- correct reclaimable_bytes

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**FAIL** · correctness **1/2** · E2E **58.65s** · checks **7/8**.

Input 650.52 tok/s · output 62.29 tok/s · avg TTFT/req 2.51s (1st turn 2.03s) · 8 model requests.

Tokens read: 60,532 (13,069 uncached) · tokens generated: 2,299 (397 thinking).

The submission failed the checks listed below.

Failed checks:

- correct duplicate_groups

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**PASS** · correctness **2/2** · E2E **46.80s** · checks **8/8**.

Input 579.20 tok/s · output 44.58 tok/s · avg TTFT/req 2.33s (1st turn 2.38s) · 6 model requests.

Tokens read: 36,454 (8,103 uncached) · tokens generated: 1,381 (284 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**PASS** · correctness **2/2** · E2E **33.45s** · checks **19/19**.

Input 642.39 tok/s · output 55.67 tok/s · avg TTFT/req 1.59s (1st turn 2.10s) · 5 model requests.

Tokens read: 18,640 (5,107 uncached) · tokens generated: 1,335 (618 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**FAIL** · correctness **1/2** · E2E **33.39s** · checks **18/19**.

Input 669.20 tok/s · output 57.31 tok/s · avg TTFT/req 1.55s (1st turn 2.05s) · 5 model requests.

Tokens read: 18,619 (5,193 uncached) · tokens generated: 1,360 (719 thinking).

The submission failed the checks listed below.

Failed checks:

- correct idle_sensors

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **35.52s** · checks **19/19**.

Input 549.60 tok/s · output 44.83 tok/s · avg TTFT/req 1.74s (1st turn 2.30s) · 5 model requests.

Tokens read: 17,212 (4,776 uncached) · tokens generated: 1,128 (553 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**FAIL** · correctness **1/2** · E2E **101.51s** · checks **18/19**.

Input 581.21 tok/s · output 50.13 tok/s · avg TTFT/req 3.16s (1st turn 2.11s) · 7 model requests.

Tokens read: 59,202 (12,868 uncached) · tokens generated: 3,875 (2,038 thinking).

Returned detector instance name apple_silicon instead of configured type zmq. The other 18 checks passed.

Failed checks:

- correct detector_types

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**FAIL** · correctness **1/2** · E2E **74.87s** · checks **18/19**.

Input 610.64 tok/s · output 47.63 tok/s · avg TTFT/req 3.09s (1st turn 2.01s) · 6 model requests.

Tokens read: 46,415 (11,309 uncached) · tokens generated: 2,594 (1,199 thinking).

The submission failed the checks listed below.

Failed checks:

- correct detector_types

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**FAIL** · correctness **1/2** · E2E **80.28s** · checks **18/19**.

Input 544.11 tok/s · output 47.64 tok/s · avg TTFT/req 4.26s (1st turn 2.65s) · 5 model requests.

Tokens read: 35,915 (11,584 uncached) · tokens generated: 2,692 (1,102 thinking).

detector_types: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct detector_types

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **32.39s** · checks **10/10**.

Input 578.01 tok/s · output 51.84 tok/s · avg TTFT/req 1.79s (1st turn 2.17s) · 5 model requests.

Tokens read: 16,978 (5,179 uncached) · tokens generated: 999 (310 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **32.37s** · checks **10/10**.

Input 561.24 tok/s · output 52.44 tok/s · avg TTFT/req 1.64s (1st turn 2.36s) · 6 model requests.

Tokens read: 21,499 (5,517 uncached) · tokens generated: 987 (180 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **43.67s** · checks **10/10**.

Input 526.37 tok/s · output 44.23 tok/s · avg TTFT/req 1.59s (1st turn 2.44s) · 7 model requests.

Tokens read: 24,851 (5,848 uncached) · tokens generated: 1,231 (258 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**PASS** · correctness **2/2** · E2E **75.95s** · checks **8/8**.

Input 546.85 tok/s · output 52.73 tok/s · avg TTFT/req 2.34s (1st turn 2.30s) · 8 model requests.

Tokens read: 46,519 (10,248 uncached) · tokens generated: 2,821 (1,267 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **63.75s** · checks **8/8**.

Input 649.01 tok/s · output 54.96 tok/s · avg TTFT/req 2.93s (1st turn 2.14s) · 5 model requests.

Tokens read: 29,680 (9,521 uncached) · tokens generated: 2,520 (1,256 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**PASS** · correctness **2/2** · E2E **49.94s** · checks **8/8**.

Input 475.71 tok/s · output 44.37 tok/s · avg TTFT/req 1.71s (1st turn 2.78s) · 7 model requests.

Tokens read: 27,418 (5,699 uncached) · tokens generated: 1,541 (326 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**FAIL** · correctness **1/2** · E2E **68.82s** · checks **10/11**.

Input 550.24 tok/s · output 48.92 tok/s · avg TTFT/req 2.78s (1st turn 2.37s) · 6 model requests.

Tokens read: 36,024 (9,167 uncached) · tokens generated: 2,443 (1,021 thinking).

The submission failed the checks listed below.

Failed checks:

- complete source-grounded candidate CSV

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**PASS** · correctness **2/2** · E2E **54.59s** · checks **11/11**.

Input 610.96 tok/s · output 50.00 tok/s · avg TTFT/req 2.97s (1st turn 2.24s) · 5 model requests.

Tokens read: 28,527 (9,085 uncached) · tokens generated: 1,865 (479 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**PASS** · correctness **2/2** · E2E **58.96s** · checks **11/11**.

Input 517.31 tok/s · output 42.66 tok/s · avg TTFT/req 3.25s (1st turn 2.68s) · 6 model requests.

Tokens read: 37,755 (10,103 uncached) · tokens generated: 1,573 (292 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**VERIFIED; completion failed** · correctness **2/2** · E2E **106.25s** · checks **11/11**.

Input 472.28 tok/s · output 47.37 tok/s · avg TTFT/req 1.87s (1st turn 2.48s) · 12 model requests.

Tokens read: 68,854 (10,579 uncached) · tokens generated: 3,821 (1,510 thinking).

All verification checks passed.

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**FAIL** · correctness **0/2** · E2E **80.95s** · checks **3/11**.

Input 524.97 tok/s · output 51.81 tok/s · avg TTFT/req 1.50s (1st turn 2.20s) · 12 model requests.

Tokens read: 69,602 (9,439 uncached) · tokens generated: 3,127 (1,735 thinking).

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

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**VERIFIED; completion failed** · correctness **2/2** · E2E **179.81s** · checks **11/11**.

Input 463.17 tok/s · output 42.41 tok/s · avg TTFT/req 2.10s (1st turn 2.41s) · 12 model requests.

Tokens read: 84,311 (11,644 uncached) · tokens generated: 3,933 (1,141 thinking).

All required values, artifacts and source/program checks passed; normal completion failed: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **97.39s** · checks **14/15**.

Input 438.06 tok/s · output 46.93 tok/s · avg TTFT/req 1.92s (1st turn 2.64s) · 12 model requests.

Tokens read: 91,966 (10,093 uncached) · tokens generated: 3,344 (1,460 thinking).

The submission failed the checks listed below.

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- correct busiest_error_minute

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**PASS** · correctness **2/2** · E2E **83.34s** · checks **15/15**.

Input 523.66 tok/s · output 51.14 tok/s · avg TTFT/req 2.33s (1st turn 2.62s) · 8 model requests.

Tokens read: 55,999 (9,761 uncached) · tokens generated: 3,163 (1,300 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**PASS** · correctness **2/2** · E2E **80.23s** · checks **15/15**.

Input 517.86 tok/s · output 41.43 tok/s · avg TTFT/req 2.42s (1st turn 2.51s) · 7 model requests.

Tokens read: 46,895 (8,788 uncached) · tokens generated: 2,524 (771 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**FAIL** · correctness **0/2** · E2E **96.14s** · checks **4/11**.

Input 526.73 tok/s · output 53.25 tok/s · avg TTFT/req 1.39s (1st turn 2.32s) · 12 model requests.

Tokens read: 69,031 (8,807 uncached) · tokens generated: 4,055 (1,566 thinking).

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

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **84.28s** · checks **11/11**.

Input 632.13 tok/s · output 50.67 tok/s · avg TTFT/req 1.95s (1st turn 2.26s) · 7 model requests.

Tokens read: 40,118 (8,616 uncached) · tokens generated: 3,341 (1,285 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**FAIL** · correctness **0/2** · E2E **119.21s** · checks **4/11**.

Input 432.09 tok/s · output 40.18 tok/s · avg TTFT/req 1.77s (1st turn 2.65s) · 12 model requests.

Tokens read: 79,707 (9,169 uncached) · tokens generated: 3,751 (1,443 thinking).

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

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-oQ6-gs128-mtp-vision"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
