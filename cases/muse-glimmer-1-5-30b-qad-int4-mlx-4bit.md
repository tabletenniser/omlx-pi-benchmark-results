# Muse Glimmer 1.5

Exact model ID: `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`.

**Combined score:** 29/30 (29/30 verified) · **Total E2E:** 90:44 (181.5s avg/task) · **Avg TTFT/req:** 15.38s (1st turn: 19.60s) · **Throughput:** 81.73 in / 22.15 out tok/s · **Tokens/task:** 34,864 read (7,708 uncached), 1,876 generated.

[Summary and matrix](../README.md) · [Exact questions](../docs/questions.md) · [Scoring](../docs/methodology.md#scoring)

Collected December 26, 2026 with Pi 1.10.0 on the same Apple M1 Max 64 GB host. See [December 2026 3-model addition](../docs/dec2026-3models.md).

[Recorded Hugging Face model](https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit)

## Trial 1 failures

All ten questions passed.

## Trial 2 failures

- [Q08: Camera cross-check](#q08-trial-2) ([question prompt](../docs/questions.md#q08)) — FAIL; 0/2; 194.32s.

## Trial 3 failures

All ten questions passed.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **146.71s** · checks **7/7**.

Input 71.82 tok/s · output 20.83 tok/s · avg TTFT/req 23.98s (1st turn 29.62s) · 4 model requests.

Tokens read: 18,930 (6,888 uncached) · tokens generated: 1,015 (272 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_large_files"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **113.22s** · checks **7/7**.

Input 89.64 tok/s · output 24.05 tok/s · avg TTFT/req 13.52s (1st turn 16.32s) · 5 model requests.

Tokens read: 23,072 (6,058 uncached) · tokens generated: 1,047 (241 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_large_files"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **107.17s** · checks **7/7**.

Input 87.91 tok/s · output 22.11 tok/s · avg TTFT/req 14.25s (1st turn 17.87s) · 4 model requests.

Tokens read: 16,597 (5,012 uncached) · tokens generated: 1,068 (296 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_large_files"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**PASS** · correctness **2/2** · E2E **113.42s** · checks **8/8**.

Input 74.38 tok/s · output 23.90 tok/s · avg TTFT/req 23.28s (1st turn 29.20s) · 3 model requests.

Tokens read: 10,530 (5,195 uncached) · tokens generated: 996 (159 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_duplicates"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**PASS** · correctness **2/2** · E2E **186.04s** · checks **8/8**.

Input 83.97 tok/s · output 23.56 tok/s · avg TTFT/req 19.78s (1st turn 16.20s) · 6 model requests.

Tokens read: 34,715 (9,966 uncached) · tokens generated: 1,545 (228 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_duplicates"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**PASS** · correctness **2/2** · E2E **128.38s** · checks **8/8**.

Input 90.50 tok/s · output 25.90 tok/s · avg TTFT/req 17.55s (1st turn 15.87s) · 4 model requests.

Tokens read: 16,710 (6,354 uncached) · tokens generated: 1,467 (296 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_duplicates"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**PASS** · correctness **2/2** · E2E **93.10s** · checks **19/19**.

Input 78.26 tok/s · output 26.77 tok/s · avg TTFT/req 14.86s (1st turn 27.23s) · 4 model requests.

Tokens read: 14,050 (4,651 uncached) · tokens generated: 834 (297 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "ha_basement_idle"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**PASS** · correctness **2/2** · E2E **86.87s** · checks **19/19**.

Input 84.30 tok/s · output 24.83 tok/s · avg TTFT/req 13.70s (1st turn 17.00s) · 4 model requests.

Tokens read: 13,066 (4,619 uncached) · tokens generated: 772 (299 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "ha_basement_idle"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **84.96s** · checks **19/19**.

Input 84.01 tok/s · output 25.29 tok/s · avg TTFT/req 12.12s (1st turn 16.12s) · 4 model requests.

Tokens read: 14,127 (4,071 uncached) · tokens generated: 882 (338 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "ha_basement_idle"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**PASS** · correctness **2/2** · E2E **215.18s** · checks **19/19**.

Input 86.58 tok/s · output 20.82 tok/s · avg TTFT/req 23.55s (1st turn 18.24s) · 5 model requests.

Tokens read: 29,200 (10,196 uncached) · tokens generated: 1,989 (765 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_recording"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**PASS** · correctness **2/2** · E2E **206.20s** · checks **19/19**.

Input 82.72 tok/s · output 22.26 tok/s · avg TTFT/req 18.40s (1st turn 17.51s) · 6 model requests.

Tokens read: 33,098 (9,131 uncached) · tokens generated: 2,106 (664 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_recording"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**PASS** · correctness **2/2** · E2E **201.15s** · checks **19/19**.

Input 83.41 tok/s · output 22.20 tok/s · avg TTFT/req 23.51s (1st turn 17.13s) · 5 model requests.

Tokens read: 27,218 (9,804 uncached) · tokens generated: 1,831 (645 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_recording"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **89.85s** · checks **10/10**.

Input 93.64 tok/s · output 27.48 tok/s · avg TTFT/req 11.04s (1st turn 16.20s) · 5 model requests.

Tokens read: 18,944 (5,170 uncached) · tokens generated: 864 (138 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_drive_storage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **111.20s** · checks **10/10**.

Input 73.98 tok/s · output 20.20 tok/s · avg TTFT/req 11.51s (1st turn 20.08s) · 5 model requests.

Tokens read: 19,026 (4,257 uncached) · tokens generated: 992 (213 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_drive_storage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **107.16s** · checks **10/10**.

Input 83.80 tok/s · output 22.56 tok/s · avg TTFT/req 12.38s (1st turn 16.95s) · 5 model requests.

Tokens read: 18,630 (5,189 uncached) · tokens generated: 913 (113 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_drive_storage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**PASS** · correctness **2/2** · E2E **123.45s** · checks **8/8**.

Input 91.00 tok/s · output 27.23 tok/s · avg TTFT/req 9.46s (1st turn 15.37s) · 7 model requests.

Tokens read: 32,855 (6,025 uncached) · tokens generated: 1,482 (173 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_calendar_conflicts"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **123.34s** · checks **8/8**.

Input 71.36 tok/s · output 24.37 tok/s · avg TTFT/req 14.30s (1st turn 23.06s) · 5 model requests.

Tokens read: 18,962 (5,102 uncached) · tokens generated: 1,200 (139 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_calendar_conflicts"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**PASS** · correctness **2/2** · E2E **140.28s** · checks **8/8**.

Input 76.05 tok/s · output 22.54 tok/s · avg TTFT/req 13.24s (1st turn 20.43s) · 6 model requests.

Tokens read: 25,540 (6,044 uncached) · tokens generated: 1,306 (193 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_calendar_conflicts"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**PASS** · correctness **2/2** · E2E **187.33s** · checks **11/11**.

Input 87.96 tok/s · output 20.96 tok/s · avg TTFT/req 12.81s (1st turn 16.78s) · 6 model requests.

Tokens read: 28,647 (6,759 uncached) · tokens generated: 2,276 (806 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_backup_budget"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**PASS** · correctness **2/2** · E2E **212.41s** · checks **11/11**.

Input 76.54 tok/s · output 20.08 tok/s · avg TTFT/req 20.48s (1st turn 19.31s) · 5 model requests.

Tokens read: 28,522 (7,836 uncached) · tokens generated: 2,175 (836 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_backup_budget"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**PASS** · correctness **2/2** · E2E **208.90s** · checks **11/11**.

Input 79.11 tok/s · output 21.76 tok/s · avg TTFT/req 16.24s (1st turn 19.63s) · 7 model requests.

Tokens read: 41,286 (8,992 uncached) · tokens generated: 2,045 (614 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_backup_budget"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**PASS** · correctness **2/2** · E2E **290.63s** · checks **11/11**.

Input 93.16 tok/s · output 23.18 tok/s · avg TTFT/req 14.07s (1st turn 20.08s) · 9 model requests.

Tokens read: 76,516 (11,799 uncached) · tokens generated: 3,740 (1,217 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "home_camera_crosscheck"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**FAIL** · correctness **0/2** · E2E **194.32s** · checks **3/11**.

Input 68.68 tok/s · output 17.30 tok/s · avg TTFT/req 6.23s (1st turn 20.48s) · 12 model requests.

Tokens read: 47,234 (5,138 uncached) · tokens generated: 2,033 (629 thinking).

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

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "home_camera_crosscheck"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**PASS** · correctness **2/2** · E2E **374.12s** · checks **11/11**.

Input 74.24 tok/s · output 19.69 tok/s · avg TTFT/req 20.33s (1st turn 19.90s) · 9 model requests.

Tokens read: 70,106 (13,583 uncached) · tokens generated: 3,725 (1,209 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "home_camera_crosscheck"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**PASS** · correctness **2/2** · E2E **174.09s** · checks **15/15**.

Input 97.70 tok/s · output 25.01 tok/s · avg TTFT/req 13.03s (1st turn 16.53s) · 6 model requests.

Tokens read: 32,978 (7,637 uncached) · tokens generated: 2,350 (694 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_log_triage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**PASS** · correctness **2/2** · E2E **326.01s** · checks **15/15**.

Input 69.68 tok/s · output 18.24 tok/s · avg TTFT/req 17.02s (1st turn 22.94s) · 9 model requests.

Tokens read: 63,813 (10,673 uncached) · tokens generated: 3,114 (1,125 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_log_triage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**PASS** · correctness **2/2** · E2E **209.28s** · checks **15/15**.

Input 80.16 tok/s · output 22.46 tok/s · avg TTFT/req 14.77s (1st turn 20.12s) · 7 model requests.

Tokens read: 47,407 (8,288 uncached) · tokens generated: 2,337 (555 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_log_triage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**PASS** · correctness **2/2** · E2E **296.70s** · checks **11/11**.

Input 99.37 tok/s · output 23.34 tok/s · avg TTFT/req 11.75s (1st turn 16.68s) · 11 model requests.

Tokens read: 96,254 (12,843 uncached) · tokens generated: 3,803 (1,272 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_meeting_slots"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **297.67s** · checks **11/11**.

Input 74.83 tok/s · output 21.63 tok/s · avg TTFT/req 20.02s (1st turn 22.42s) · 8 model requests.

Tokens read: 64,695 (11,984 uncached) · tokens generated: 2,870 (880 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_meeting_slots"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**PASS** · correctness **2/2** · E2E **294.39s** · checks **11/11**.

Input 80.59 tok/s · output 24.81 tok/s · avg TTFT/req 18.55s (1st turn 22.82s) · 8 model requests.

Tokens read: 63,206 (11,961 uncached) · tokens generated: 3,492 (940 thinking).

All verification checks passed with normal completion.

[Exact question & task prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_meeting_slots"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
