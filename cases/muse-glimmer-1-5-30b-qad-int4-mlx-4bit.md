# Muse Glimmer 1.5

Exact model ID: `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`.

[Summary and matrix](../README.md) · [Scoring](../docs/methodology.md#scoring)

Collected December 26, 2026 with Pi 1.10.0 on the same Apple M1 Max 64 GB host. See [December 2026 3-model addition](../docs/dec2026-3models.md).

[Recorded Hugging Face model](https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit)

## Trial 1 failures

All ten questions passed.

## Trial 2 failures

- [Q08: Camera cross-check](#q08-trial-2) — FAIL; 0/2; 194.32s.

## Trial 3 failures

All ten questions passed.

<a id="q01-trial-1"></a>
## Q01 · Trial 1: Largest files

**PASS** · correctness **2/2** · E2E **146.71s** · checks **7/7**.

Input 71.82 tok/s · output 20.83 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_large_files"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-2"></a>
## Q01 · Trial 2: Largest files

**PASS** · correctness **2/2** · E2E **113.22s** · checks **7/7**.

Input 89.64 tok/s · output 24.05 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_large_files"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q01-trial-3"></a>
## Q01 · Trial 3: Largest files

**PASS** · correctness **2/2** · E2E **107.17s** · checks **7/7**.

Input 87.91 tok/s · output 22.11 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q01) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_large_files"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-1"></a>
## Q02 · Trial 1: Exact duplicates

**PASS** · correctness **2/2** · E2E **113.42s** · checks **8/8**.

Input 74.38 tok/s · output 23.90 tok/s · 3 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_duplicates"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-2"></a>
## Q02 · Trial 2: Exact duplicates

**PASS** · correctness **2/2** · E2E **186.04s** · checks **8/8**.

Input 83.97 tok/s · output 23.56 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_duplicates"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q02-trial-3"></a>
## Q02 · Trial 3: Exact duplicates

**PASS** · correctness **2/2** · E2E **128.38s** · checks **8/8**.

Input 90.50 tok/s · output 25.90 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q02) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_duplicates"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-1"></a>
## Q03 · Trial 1: HA basement guards

**PASS** · correctness **2/2** · E2E **93.10s** · checks **19/19**.

Input 78.26 tok/s · output 26.77 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "ha_basement_idle"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-2"></a>
## Q03 · Trial 2: HA basement guards

**PASS** · correctness **2/2** · E2E **86.87s** · checks **19/19**.

Input 84.30 tok/s · output 24.83 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "ha_basement_idle"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q03-trial-3"></a>
## Q03 · Trial 3: HA basement guards

**PASS** · correctness **2/2** · E2E **84.96s** · checks **19/19**.

Input 84.01 tok/s · output 25.29 tok/s · 4 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q03) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "ha_basement_idle"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-1"></a>
## Q04 · Trial 1: Frigate configuration

**PASS** · correctness **2/2** · E2E **215.18s** · checks **19/19**.

Input 86.58 tok/s · output 20.82 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_recording"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-2"></a>
## Q04 · Trial 2: Frigate configuration

**PASS** · correctness **2/2** · E2E **206.20s** · checks **19/19**.

Input 82.72 tok/s · output 22.26 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_recording"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q04-trial-3"></a>
## Q04 · Trial 3: Frigate configuration

**PASS** · correctness **2/2** · E2E **201.15s** · checks **19/19**.

Input 83.41 tok/s · output 22.20 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q04) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_recording"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-1"></a>
## Q05 · Trial 1: Drive storage

**PASS** · correctness **2/2** · E2E **89.85s** · checks **10/10**.

Input 93.64 tok/s · output 27.48 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_drive_storage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-2"></a>
## Q05 · Trial 2: Drive storage

**PASS** · correctness **2/2** · E2E **111.20s** · checks **10/10**.

Input 73.98 tok/s · output 20.20 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_drive_storage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q05-trial-3"></a>
## Q05 · Trial 3: Drive storage

**PASS** · correctness **2/2** · E2E **107.16s** · checks **10/10**.

Input 83.80 tok/s · output 22.56 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q05) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_drive_storage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-1"></a>
## Q06 · Trial 1: Calendar conflicts

**PASS** · correctness **2/2** · E2E **123.45s** · checks **8/8**.

Input 91.00 tok/s · output 27.23 tok/s · 7 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_calendar_conflicts"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-2"></a>
## Q06 · Trial 2: Calendar conflicts

**PASS** · correctness **2/2** · E2E **123.34s** · checks **8/8**.

Input 71.36 tok/s · output 24.37 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_calendar_conflicts"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q06-trial-3"></a>
## Q06 · Trial 3: Calendar conflicts

**PASS** · correctness **2/2** · E2E **140.28s** · checks **8/8**.

Input 76.05 tok/s · output 22.54 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q06) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_calendar_conflicts"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-1"></a>
## Q07 · Trial 1: Backup optimization

**PASS** · correctness **2/2** · E2E **187.33s** · checks **11/11**.

Input 87.96 tok/s · output 20.96 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_backup_budget"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-2"></a>
## Q07 · Trial 2: Backup optimization

**PASS** · correctness **2/2** · E2E **212.41s** · checks **11/11**.

Input 76.54 tok/s · output 20.08 tok/s · 5 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_backup_budget"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q07-trial-3"></a>
## Q07 · Trial 3: Backup optimization

**PASS** · correctness **2/2** · E2E **208.90s** · checks **11/11**.

Input 79.11 tok/s · output 21.76 tok/s · 7 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q07) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "mac_backup_budget"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-1"></a>
## Q08 · Trial 1: Camera cross-check

**PASS** · correctness **2/2** · E2E **290.63s** · checks **11/11**.

Input 93.16 tok/s · output 23.18 tok/s · 9 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "home_camera_crosscheck"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-2"></a>
## Q08 · Trial 2: Camera cross-check

**FAIL** · correctness **0/2** · E2E **194.32s** · checks **3/11**.

Input 68.68 tok/s · output 17.30 tok/s · 12 model requests.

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

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "home_camera_crosscheck"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q08-trial-3"></a>
## Q08 · Trial 3: Camera cross-check

**PASS** · correctness **2/2** · E2E **374.12s** · checks **11/11**.

Input 74.24 tok/s · output 19.69 tok/s · 9 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q08) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "home_camera_crosscheck"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-1"></a>
## Q09 · Trial 1: Frigate log analysis

**PASS** · correctness **2/2** · E2E **174.09s** · checks **15/15**.

Input 97.70 tok/s · output 25.01 tok/s · 6 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_log_triage"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-2"></a>
## Q09 · Trial 2: Frigate log analysis

**PASS** · correctness **2/2** · E2E **326.01s** · checks **15/15**.

Input 69.68 tok/s · output 18.24 tok/s · 9 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_log_triage"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q09-trial-3"></a>
## Q09 · Trial 3: Frigate log analysis

**PASS** · correctness **2/2** · E2E **209.28s** · checks **15/15**.

Input 80.16 tok/s · output 22.46 tok/s · 7 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q09) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "frigate_log_triage"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-1"></a>
## Q10 · Trial 1: Meeting availability

**PASS** · correctness **2/2** · E2E **296.70s** · checks **11/11**.

Input 99.37 tok/s · output 23.34 tok/s · 11 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_meeting_slots"`, and `trial == 1` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-2"></a>
## Q10 · Trial 2: Meeting availability

**PASS** · correctness **2/2** · E2E **297.67s** · checks **11/11**.

Input 74.83 tok/s · output 21.63 tok/s · 8 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_meeting_slots"`, and `trial == 2` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).

<a id="q10-trial-3"></a>
## Q10 · Trial 3: Meeting availability

**PASS** · correctness **2/2** · E2E **294.39s** · checks **11/11**.

Input 80.59 tok/s · output 24.81 tok/s · 8 model requests.

All verification checks passed with normal completion.

[Exact prompt](../docs/questions.md#q10) · [Full scored records: dec2026-3models.jsonl.gz](../data/daily/dec2026-3models.jsonl.gz?raw=1)

In that JSONL file, select `model == "Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit"`, `task == "gws_meeting_slots"`, and `trial == 3` for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).
