# Ornith Vision 4-bit

Exact model ID: `Ornith-1.5-35B-A3B-Vision-MTPLX-4bit`.

**Combined score:** 20/30 (20/30 verified) · **Total E2E:** 44:06 (88.2s avg/task) · **Avg TTFT/req:** 3.54s (1st turn: 3.21s) · **Throughput:** 403.88 in / 54.00 out tok/s · **Tokens/task:** 57,944 read (10,965 uncached), 3,152 generated.

[Summary and matrix](../README.md) · [Exact questions](../docs/questions.md) · [Scoring](../docs/methodology.md#scoring)

[Recorded Hugging Face model](https://huggingface.co/zwcf5200/Ornith-1.5-35B-A3B-Vision-MTPLX-4bit)

## Trial 1 failures

- [Q03: HA basement guards](#q03-trial-1) ([question prompt](../docs/questions.md#q03)) — FAIL; 1/2; 35.39s.
- [Q04: Frigate configuration](#q04-trial-1) ([question prompt](../docs/questions.md#q04)) — FAIL; 1/2; 88.96s.
- [Q07: Backup optimization](#q07-trial-1) ([question prompt](../docs/questions.md#q07)) — FAIL; 1/2; 73.80s.
- [Q08: Camera cross-check](#q08-trial-1) ([question prompt](../docs/questions.md#q08)) — FAIL; 1/2; 149.81s.

## Trial 2 failures

- [Q08: Camera cross-check](#q08-trial-2) ([question prompt](../docs/questions.md#q08)) — FAIL; 1/2; 194.11s.
- [Q09: Frigate log analysis](#q09-trial-2) ([question prompt](../docs/questions.md#q09)) — FAIL; 1/2; 113.36s.

## Trial 3 failures

- [Q02: Exact duplicates](#q02-trial-3) ([question prompt](../docs/questions.md#q02)) — FAIL; 1/2; 68.06s.
- [Q04: Frigate configuration](#q04-trial-3) ([question prompt](../docs/questions.md#q04)) — FAIL; 1/2; 96.32s.
- [Q08: Camera cross-check](#q08-trial-3) ([question prompt](../docs/questions.md#q08)) — FAIL; 1/2; 237.26s.
- [Q09: Frigate log analysis](#q09-trial-3) ([question prompt](../docs/questions.md#q09)) — FAIL; 1/2; 114.83s.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **34.34s** · checks **7/7**.

Input 466.29 tok/s · output 56.18 tok/s · avg TTFT/req 3.23s (1st turn 3.04s) · 5 model requests.

Tokens read: 24,222 (7,526 uncached) · tokens generated: 945 (136 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **55.73s** · checks **7/7**.

Input 440.01 tok/s · output 70.87 tok/s · avg TTFT/req 2.09s (1st turn 2.70s) · 10 model requests.

Tokens read: 46,337 (9,183 uncached) · tokens generated: 2,326 (779 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **50.76s** · checks **7/7**.

Input 402.58 tok/s · output 53.73 tok/s · avg TTFT/req 2.61s (1st turn 3.10s) · 7 model requests.

Tokens read: 28,279 (7,347 uncached) · tokens generated: 1,619 (298 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_large_files"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**PASS** · correctness **2/2** · E2E **57.70s** · checks **8/8**.

Input 459.15 tok/s · output 55.98 tok/s · avg TTFT/req 3.84s (1st turn 3.04s) · 5 model requests.

Tokens read: 32,435 (8,811 uncached) · tokens generated: 2,056 (683 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**PASS** · correctness **2/2** · E2E **87.34s** · checks **8/8**.

Input 461.96 tok/s · output 72.43 tok/s · avg TTFT/req 2.71s (1st turn 2.62s) · 12 model requests.

Tokens read: 103,372 (15,009 uncached) · tokens generated: 3,814 (806 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**FAIL** · correctness **1/2** · E2E **68.06s** · checks **7/8**.

Input 401.24 tok/s · output 58.28 tok/s · avg TTFT/req 6.87s (1st turn 3.69s) · 4 model requests.

Tokens read: 24,286 (11,030 uncached) · tokens generated: 2,259 (322 thinking).

total_bytes_hashed: incorrect value.

Failed checks:

- correct total_bytes_hashed

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_duplicates"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**FAIL** · correctness **1/2** · E2E **35.39s** · checks **18/19**.

Input 439.86 tok/s · output 58.58 tok/s · avg TTFT/req 2.29s (1st turn 3.17s) · 5 model requests.

Tokens read: 18,349 (5,032 uncached) · tokens generated: 1,314 (611 thinking).

Identified both correct motion sensors but reversed the explicitly requested sorted order. All other checks passed.

Failed checks:

- correct idle_sensors

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**PASS** · correctness **2/2** · E2E **36.59s** · checks **19/19**.

Input 506.84 tok/s · output 67.01 tok/s · avg TTFT/req 1.88s (1st turn 2.83s) · 6 model requests.

Tokens read: 24,569 (5,707 uncached) · tokens generated: 1,548 (676 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **41.65s** · checks **19/19**.

Input 412.29 tok/s · output 53.57 tok/s · avg TTFT/req 2.55s (1st turn 3.50s) · 5 model requests.

Tokens read: 18,831 (5,265 uncached) · tokens generated: 1,432 (819 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "ha_basement_idle"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**FAIL** · correctness **1/2** · E2E **88.96s** · checks **18/19**.

Input 414.93 tok/s · output 60.53 tok/s · avg TTFT/req 4.19s (1st turn 3.26s) · 7 model requests.

Tokens read: 58,840 (12,170 uncached) · tokens generated: 3,476 (1,241 thinking).

Inverted the label override mapping: {bus:5, truck:7} rather than the source mapping {5:bus, 7:truck}. The detector type and other fields were correct.

Failed checks:

- correct label_overrides

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**PASS** · correctness **2/2** · E2E **65.87s** · checks **19/19**.

Input 528.37 tok/s · output 58.75 tok/s · avg TTFT/req 4.23s (1st turn 2.59s) · 5 model requests.

Tokens read: 34,975 (11,175 uncached) · tokens generated: 2,524 (1,192 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**FAIL** · correctness **1/2** · E2E **96.32s** · checks **18/19**.

Input 388.31 tok/s · output 50.05 tok/s · avg TTFT/req 6.31s (1st turn 3.43s) · 5 model requests.

Tokens read: 35,935 (12,255 uncached) · tokens generated: 3,130 (1,258 thinking).

detector_types: one or more nested values/order differ; see exact expected/actual evidence.

Failed checks:

- correct detector_types

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "frigate_recording"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **30.35s** · checks **10/10**.

Input 504.99 tok/s · output 62.05 tok/s · avg TTFT/req 2.56s (1st turn 3.18s) · 4 model requests.

Tokens read: 14,006 (5,161 uncached) · tokens generated: 1,071 (162 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **29.43s** · checks **10/10**.

Input 523.68 tok/s · output 73.84 tok/s · avg TTFT/req 1.74s (1st turn 2.49s) · 6 model requests.

Tokens read: 23,088 (5,462 uncached) · tokens generated: 1,146 (188 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **46.67s** · checks **10/10**.

Input 398.20 tok/s · output 58.97 tok/s · avg TTFT/req 2.78s (1st turn 3.68s) · 5 model requests.

Tokens read: 18,618 (5,531 uncached) · tokens generated: 1,749 (660 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_drive_storage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**PASS** · correctness **2/2** · E2E **98.02s** · checks **8/8**.

Input 453.36 tok/s · output 64.66 tok/s · avg TTFT/req 4.57s (1st turn 2.70s) · 7 model requests.

Tokens read: 58,077 (14,494 uncached) · tokens generated: 4,024 (1,531 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: original6.jsonl.gz](../data/daily/original6.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **71.94s** · checks **8/8**.

Input 468.00 tok/s · output 61.51 tok/s · avg TTFT/req 2.81s (1st turn 2.71s) · 9 model requests.

Tokens read: 57,897 (11,817 uncached) · tokens generated: 2,658 (934 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**PASS** · correctness **2/2** · E2E **85.22s** · checks **8/8**.

Input 360.26 tok/s · output 53.77 tok/s · avg TTFT/req 4.39s (1st turn 3.86s) · 8 model requests.

Tokens read: 58,288 (12,663 uncached) · tokens generated: 2,534 (540 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_calendar_conflicts"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**FAIL** · correctness **1/2** · E2E **73.80s** · checks **9/11**.

Input 414.60 tok/s · output 51.92 tok/s · avg TTFT/req 3.90s (1st turn 3.09s) · 6 model requests.

Tokens read: 37,017 (9,710 uncached) · tokens generated: 2,494 (886 thinking).

The optimal subset and candidate CSV were correct. candidate_count and candidate_total_bytes described the9 selected files rather than all16 candidates: selected bytes20971238 instead of candidate bytes40794599. Other9checks passed.

Failed checks:

- correct candidate_count
- correct candidate_total_bytes

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**PASS** · correctness **2/2** · E2E **57.88s** · checks **11/11**.

Input 456.26 tok/s · output 53.96 tok/s · avg TTFT/req 4.18s (1st turn 2.78s) · 5 model requests.

Tokens read: 28,710 (9,545 uncached) · tokens generated: 1,909 (549 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**PASS** · correctness **2/2** · E2E **77.18s** · checks **11/11**.

Input 382.71 tok/s · output 48.48 tok/s · avg TTFT/req 4.34s (1st turn 4.01s) · 7 model requests.

Tokens read: 52,303 (11,623 uncached) · tokens generated: 2,138 (610 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "mac_backup_budget"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**FAIL** · correctness **1/2** · E2E **149.81s** · checks **7/11**.

Input 374.58 tok/s · output 53.76 tok/s · avg TTFT/req 2.95s (1st turn 3.45s) · 12 model requests.

Tokens read: 98,451 (13,264 uncached) · tokens generated: 6,001 (2,796 thinking).

The submission failed the checks listed below.

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- correct automation_count
- correct automations
- correct referenced_camera_names
- correct unreferenced_frigate_cameras

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**FAIL** · correctness **1/2** · E2E **194.11s** · checks **10/11**.

Input 369.36 tok/s · output 44.50 tok/s · avg TTFT/req 5.03s (1st turn 3.22s) · 12 model requests.

Tokens read: 176,730 (22,276 uncached) · tokens generated: 5,756 (2,766 thinking).

The submission failed the checks listed below.

Failed checks:

- correct automations

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**FAIL** · correctness **1/2** · E2E **237.26s** · checks **7/11**.

Input 312.00 tok/s · output 39.55 tok/s · avg TTFT/req 5.92s (1st turn 3.49s) · 12 model requests.

Tokens read: 175,869 (22,149 uncached) · tokens generated: 6,431 (3,945 thinking).

automation_count: incorrect value. automations: one or more nested values/order differ; see exact expected/actual evidence. referenced_camera_names: one or more nested values/order differ; see exact expected/actual evidence. unreferenced_frigate_cameras: one or more nested values/order differ; see exact expected/actual evidence. Completion error: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- correct automation_count
- correct automations
- correct referenced_camera_names
- correct unreferenced_frigate_cameras

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "home_camera_crosscheck"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**PASS** · correctness **2/2** · E2E **97.30s** · checks **15/15**.

Input 373.41 tok/s · output 53.18 tok/s · avg TTFT/req 3.45s (1st turn 3.54s) · 10 model requests.

Tokens read: 93,560 (12,890 uncached) · tokens generated: 3,224 (1,281 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **113.36s** · checks **11/15**.

Input 419.51 tok/s · output 62.33 tok/s · avg TTFT/req 2.77s (1st turn 3.01s) · 12 model requests.

Tokens read: 109,409 (13,936 uncached) · tokens generated: 4,867 (2,425 thinking).

The submission failed the checks listed below.

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- correct first_error_utc
- correct last_error_utc
- correct busiest_error_minute
- correct crashes_by_camera

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**FAIL** · correctness **1/2** · E2E **114.83s** · checks **6/15**.

Input 336.30 tok/s · output 53.85 tok/s · avg TTFT/req 3.15s (1st turn 4.08s) · 12 model requests.

Tokens read: 106,208 (12,692 uncached) · tokens generated: 3,973 (1,571 thinking).

The required complete CSV did not match its source-grounded contract. parsed_lines: incorrect value. unparsed_lines: incorrect value. level_counts: one or more nested values/order differ; see exact expected/actual evidence. top_error_components: one or more nested values/order differ; see exact expected/actual evidence. first_error_utc: expected str, received NoneType. last_error_utc: expected str, received NoneType. busiest_error_minute: expected dict, received NoneType. crashes_by_camera: one or more nested values/order differ; see exact expected/actual evidence. Completion error: 429: {"message":"Benchmark limit: twelve model requests per task."}

Completion error:

```text
429: {"message":"Benchmark limit: twelve model requests per task."}
```

Failed checks:

- complete error-component CSV
- correct parsed_lines
- correct unparsed_lines
- correct level_counts
- correct top_error_components
- correct first_error_utc
- correct last_error_utc
- correct busiest_error_minute
- correct crashes_by_camera

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "frigate_log_triage"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**PASS** · correctness **2/2** · E2E **130.71s** · checks **11/11**.

Input 393.47 tok/s · output 49.85 tok/s · avg TTFT/req 3.72s (1st turn 3.41s) · 7 model requests.

Tokens read: 43,028 (10,250 uncached) · tokens generated: 5,102 (2,955 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: added4.jsonl.gz](../data/daily/added4.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **128.87s** · checks **11/11**.

Input 475.55 tok/s · output 59.06 tok/s · avg TTFT/req 2.97s (1st turn 3.03s) · 8 model requests.

Tokens read: 51,530 (11,299 uncached) · tokens generated: 5,992 (2,981 thinking).

All verification checks passed.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: repeat10.jsonl.gz](../data/daily/repeat10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**PASS** · correctness **2/2** · E2E **190.89s** · checks **11/11**.

Input 351.56 tok/s · output 48.42 tok/s · avg TTFT/req 3.24s (1st turn 3.72s) · 12 model requests.

Tokens read: 85,096 (13,672 uncached) · tokens generated: 7,041 (3,511 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: third10.jsonl.gz](../data/daily/third10.jsonl.gz?raw=1)

In that JSONL file, select `model == "Ornith-1.5-35B-A3B-Vision-MTPLX-4bit"` and `task == "gws_meeting_slots"` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
