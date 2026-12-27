#!/usr/bin/env python3
"""Generate and validate the compact benchmark report using saved results only."""
import argparse
import csv
import gzip
import hashlib
import html
import json
import math
import os
import re
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

NAMES = ['Ornith 6-bit', 'Ornith Vision 4-bit', 'Ruka Ornith oQ6', 'Qwen3.6 UD',
         'Qwen3.6 nvfp4', 'Qwen3.8 stock', 'Qwen3.8 Youssofal', 'Qwen3.8 Jundot', 'Muse Glimmer', 'Gemma 4']
DEC2026_LABELS = {
    'Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit': 'Muse Glimmer 1.5',
    'Qwen4-35B-A3B-oQ4e-mtp': 'Qwen4 oQ4e',
    'Qwen4-35B-A3B-oQ6e-mtp': 'Qwen4 oQ6e',
}
QUESTIONS = ['Largest files', 'Exact duplicates', 'HA basement guards', 'Frigate configuration',
             'Drive storage', 'Calendar conflicts', 'Backup optimization', 'Camera cross-check',
             'Frigate log analysis', 'Meeting availability']
QUESTION_SUMMARIES = [
    'List top-level files in Downloads & Movies, find largest files and totals, save inventory CSV + answer JSON',
    'Hash allowlisted media files (<=10 MiB) in Downloads, detect exact SHA-256 duplicates, save checksums CSV + answer JSON',
    'Read Home Assistant automations via home-read, identify basement no-motion light-off guard rules and entities',
    'Read Frigate configuration via home-read, summarize recording retention, detector model, and per-camera settings',
    'Query Google Drive storage quota and largest owned files via read-only gws CLI',
    'Query Google Calendar events for the fixed window via gws CLI, identify overlapping timed event conflicts',
    'Write & run plan_backup.py to select an optimal <=20 MiB subset of up to 16 local candidates with tie-breaking + CSV',
    'Write & run audit_cameras.py cross-checking HA light.turn_off automations against Frigate camera config',
    'Write & run analyze_log.py parsing a 1.6 MB frozen redacted Frigate debug log for error counts, busiest minute, and crashes',
    'Write & run find_slots.py computing free work-hour meeting slots across a DST transition from Google Calendar events',
]


def load(root, name):
    path = root / name
    return json.loads(gzip.decompress(path.read_bytes()) if path.suffix == '.gz' else path.read_text())


def raw_rows(root, name):
    return [json.loads(line) for line in gzip.decompress((root / name).read_bytes()).splitlines() if line.strip()]


def trials(root):
    result = [raw_rows(root, 'data/daily/original6.jsonl.gz') + raw_rows(root, 'data/daily/added4.jsonl.gz'),
              raw_rows(root, 'data/daily/repeat10.jsonl.gz')]
    if (root / 'data/daily/third10.jsonl.gz').exists():
        result.append(raw_rows(root, 'data/daily/third10.jsonl.gz'))
    if (root / 'data/daily/dec2026-3models.jsonl.gz').exists():
        extra = raw_rows(root, 'data/daily/dec2026-3models.jsonl.gz')
        for idx, bucket in enumerate(result, 1):
            bucket.extend(r for r in extra if r['trial'] == idx)
    return result


def all_models(root):
    manifest = load(root, 'metadata/model-task-manifest.json.gz')
    models = list(manifest['models'])
    extra_ids = set()
    if (root / 'metadata/dec2026-3models-manifest.json.gz').exists():
        extra_manifest = load(root, 'metadata/dec2026-3models-manifest.json.gz')
        models.extend(extra_manifest['models'])
        extra_ids = {m['id'] for m in extra_manifest['models']}
    return manifest, models, extra_ids


def ttft_map(root):
    path = root / 'metadata/ttft-metrics.json.gz'
    if not path.exists():
        return {}
    return load(root, 'metadata/ttft-metrics.json.gz')['cases']


def duration(seconds):
    minutes, seconds = divmod(round(seconds), 60)
    return f'{minutes}:{seconds:02d}'


def slug(value):
    return re.sub('[^a-z0-9]+', '-', value.lower()).strip('-')


def correct(row):
    return 2 if row['verified'] else int(any(c['passed'] for c in row['checks'] if c['name'].startswith(('correct ', 'complete '))))


def state(row):
    return 'PASS' if row['passed'] else 'VERIFIED; completion failed' if row['verified'] else 'FAIL'


def esc(value):
    return html.escape(str(value)).replace('|', '&#124;').replace('\n', '<br>')


def stats(rows, ttfts=None, trial_lookup=None):
    total = sum(r['e2e_s'] for r in rows)
    inp, out = sum(r['input_eval_s'] for r in rows), sum(r['output_eval_s'] for r in rows)
    total_read = sum(r['input_tokens'] for r in rows)
    uncached = sum(r['computed_input_tokens'] for r in rows)
    generated = sum(r['output_tokens'] for r in rows)
    reasoning = sum(r.get('reasoning_tokens', 0) for r in rows)
    requests = sum(r['model_requests'] for r in rows)
    n = len(rows)
    res = dict(
        score=sum(r['passed'] for r in rows),
        verified=sum(r['verified'] for r in rows),
        total_e2e_s=total,
        mean_e2e_s=total / n,
        input_tokens=uncached,
        total_input_tokens=total_read,
        avg_input_tokens=total_read / n,
        avg_uncached_input_tokens=uncached / n,
        input_eval_s=inp,
        output_tokens=generated,
        avg_output_tokens=generated / n,
        reasoning_tokens=reasoning,
        avg_reasoning_tokens=reasoning / n,
        avg_requests=requests / n,
        output_eval_s=out,
        input_tok_s=uncached / inp,
        output_tok_s=generated / out,
    )
    if ttfts is not None and trial_lookup is not None:
        req_sum, req_cnt, firsts = 0.0, 0, []
        for r in rows:
            t_idx = trial_lookup(r)
            rec = ttfts.get(f"{r['model']}|{r['task']}|{t_idx}")
            if rec:
                req_sum += rec['request_ttft_sum_s']
                req_cnt += rec['request_ttft_count']
                firsts.append(rec['first_turn_ttft_s'])
        res['mean_request_ttft_s'] = req_sum / req_cnt if req_cnt else None
        res['mean_first_turn_ttft_s'] = sum(firsts) / len(firsts) if firsts else None
    return res


def csv_file(path, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def link(label, href):
    return f'<a href="{html.escape(href, quote=True)}">{html.escape(str(label))}</a>'


def link_html(inner_html, href):
    return f'<a href="{html.escape(href, quote=True)}">{inner_html}</a>'


def table(rows, numeric=False):
    # GitHub preserves nowrap and provides horizontal overflow for wide tables.
    lines = ['<table>', '<thead>', '<tr>']
    lines += [f'<th nowrap scope="col">{cell}</th>' for cell in rows[0]]
    lines += ['</tr>', '</thead>', '<tbody>']
    for row in rows[1:]:
        lines.append('<tr>')
        for i, cell in enumerate(row):
            align = ' align="right"' if numeric and i else ''
            lines.append(f'<td nowrap{align}>{cell}</td>')
        lines.append('</tr>')
    return lines + ['</tbody>', '</table>']


def fmt_opt(value, fmt='{:.2f}'):
    return fmt.format(value) if value is not None else '—'


def render(root):
    manifest, model_list, extra_ids = all_models(root)
    tasks = manifest['tasks']
    datasets = trials(root)
    ttfts = ttft_map(root)
    trial_count = len(datasets)
    model_count = len(model_list)
    mappings = [{(r['model'], r['task']): r for r in rows} for rows in datasets]
    notes = load(root, 'metadata/case-notes.json.gz')
    if (root / 'metadata/trial-3-case-notes.json.gz').exists():
        notes.update(load(root, 'metadata/trial-3-case-notes.json.gz'))
    if (root / 'metadata/dec2026-3models-case-notes.json.gz').exists():
        notes.update(load(root, 'metadata/dec2026-3models-case-notes.json.gz'))
    old_notes = load(root, 'metadata/original-failure-notes.json.gz')
    labels = dict(zip((m['id'] for m in manifest['models']), NAMES))
    labels.update(DEC2026_LABELS)
    scores = {m['id']: [sum(r['passed'] for r in rows if r['model'] == m['id']) for rows in datasets] for m in model_list}
    models = sorted(model_list, key=lambda m: (-sum(scores[m['id']]), -scores[m['id']][-1]))

    summary, all_cases = [], []
    core_summary = [[
        'Model',
        f'Quality<br>score /{10 * trial_count}',
        f'Verified<br>/{10 * trial_count}',
        f'Total E2E<br>({10 * trial_count} tasks)',
        'Avg latency<br>/ task (s)',
        'Avg TTFT<br>/ req (s)',
        '1st-turn<br>TTFT (s)',
        'Input<br>tok/s',
        'Output<br>tok/s',
        'Avg tokens<br>read / task',
        'Avg uncached<br>read / task',
        'Avg tokens<br>gen / task',
        'Avg reqs<br>/ task',
    ]]
    per_trial_table = [[
        'Model',
        f'Combined<br>score /{10 * trial_count}',
        f'All {trial_count} trials<br>total E2E (m:ss)',
    ] + [
        f'Trial #{trial}<br>{label}'
        for trial in range(1, trial_count + 1)
        for label in ('score /10', 'total E2E (m:ss)', 'TTFT / req (s)', 'input tok/s', 'output tok/s')
    ]]
    matrix = [['Model'] + [link_html(f'Q{i:02d}<br>{html.escape(QUESTIONS[i - 1])}', f'docs/questions.md#q{i:02d}') for i in range(1, 11)]]

    for model in models:
        mid, name = model['id'], labels[model['id']]
        is_extra = mid in extra_ids
        path = f'cases/{slug(mid)}.md'
        records = [[mapping[mid, t['id']] for t in tasks] for mapping in mappings]
        summaries = [stats(rows, ttfts, lambda _r, tr=tr: tr) for tr, rows in enumerate(records, 1)]
        flat_with_trial = [(tr, r) for tr, rows in enumerate(records, 1) for r in rows]
        flat_rows = [r for _, r in flat_with_trial]
        trial_by_id = {id(r): tr for tr, r in flat_with_trial}
        overall_stats = stats(flat_rows, ttfts, lambda r: trial_by_id[id(r)])
        combined = overall_stats['score']
        combined_verified = overall_stats['verified']
        combined_time = overall_stats['total_e2e_s']

        summary.append({
            'model': mid,
            'display_name': name,
            'combined_score': combined,
            'combined_verified': combined_verified,
            'combined_total_e2e_s': combined_time,
            'mean_e2e_s': overall_stats['mean_e2e_s'],
            'mean_request_ttft_s': overall_stats['mean_request_ttft_s'],
            'mean_first_turn_ttft_s': overall_stats['mean_first_turn_ttft_s'],
            'overall_input_tok_s': overall_stats['input_tok_s'],
            'overall_output_tok_s': overall_stats['output_tok_s'],
            'avg_input_tokens_per_task': overall_stats['avg_input_tokens'],
            'avg_uncached_input_tokens_per_task': overall_stats['avg_uncached_input_tokens'],
            'avg_output_tokens_per_task': overall_stats['avg_output_tokens'],
            'avg_reasoning_tokens_per_task': overall_stats['avg_reasoning_tokens'],
            'avg_requests_per_task': overall_stats['avg_requests'],
            **{
                f'trial_{i}_{k}': s[k]
                for i, s in enumerate(summaries, 1)
                for k in ('score', 'verified', 'total_e2e_s', 'mean_e2e_s', 'mean_request_ttft_s',
                          'mean_first_turn_ttft_s', 'input_tokens', 'total_input_tokens',
                          'input_eval_s', 'output_tokens', 'output_eval_s', 'input_tok_s', 'output_tok_s')
            },
        })

        core_summary.append([
            link(name, path),
            link(f'{combined}/{10 * trial_count}', path),
            f'{combined_verified}/{10 * trial_count}',
            duration(combined_time),
            f"{overall_stats['mean_e2e_s']:.1f}",
            fmt_opt(overall_stats['mean_request_ttft_s']),
            fmt_opt(overall_stats['mean_first_turn_ttft_s']),
            f"{overall_stats['input_tok_s']:.2f}",
            f"{overall_stats['output_tok_s']:.2f}",
            f"{overall_stats['avg_input_tokens']:,.0f}",
            f"{overall_stats['avg_uncached_input_tokens']:,.0f}",
            f"{overall_stats['avg_output_tokens']:,.0f}",
            f"{overall_stats['avg_requests']:.1f}",
        ])

        row_cells = [link(name, path), link(f'{combined}/{10 * trial_count}', path), duration(combined_time)]
        for trial, s in enumerate(summaries, 1):
            row_cells += [
                link(f'{s["score"]}/10', f'{path}#trial-{trial}-failures'),
                duration(s['total_e2e_s']),
                fmt_opt(s['mean_request_ttft_s']),
                f'{s["input_tok_s"]:.2f}',
                f'{s["output_tok_s"]:.2f}',
            ]
        per_trial_table.append(row_cells)

        page = [
            f'# {name}', '',
            f'Exact model ID: `{mid}`.', '',
            f'**Combined score:** {combined}/{10 * trial_count} ({combined_verified}/{10 * trial_count} verified) · '
            f'**Total E2E:** {duration(combined_time)} ({overall_stats["mean_e2e_s"]:.1f}s avg/task) · '
            f'**Avg TTFT/req:** {fmt_opt(overall_stats["mean_request_ttft_s"])}s (1st turn: {fmt_opt(overall_stats["mean_first_turn_ttft_s"])}s) · '
            f'**Throughput:** {overall_stats["input_tok_s"]:.2f} in / {overall_stats["output_tok_s"]:.2f} out tok/s · '
            f'**Tokens/task:** {overall_stats["avg_input_tokens"]:,.0f} read ({overall_stats["avg_uncached_input_tokens"]:,.0f} uncached), {overall_stats["avg_output_tokens"]:,.0f} generated.', '',
            '[Summary and matrix](../README.md) · [Exact questions](../docs/questions.md) · [Scoring](../docs/methodology.md#scoring)', '',
        ]
        if is_extra:
            page += ['Collected December 26, 2026 with Pi 1.10.0 on the same Apple M1 Max 64 GB host. See [December 2026 3-model addition](../docs/dec2026-3models.md).', '']
        hub = model.get('display_name', '')
        if '/' in hub and not hub.startswith('/'):
            page += [f'[Recorded Hugging Face model](https://huggingface.co/{quote(hub, safe="/._-")})', '']
        for trial, mapping in enumerate(mappings, 1):
            page += [f'## Trial {trial} failures', '']
            failures = [(i, mapping[mid, t['id']]) for i, t in enumerate(tasks, 1) if not mapping[mid, t['id']]['passed']]
            page += [
                f'- [Q{i:02d}: {QUESTIONS[i - 1]}](#q{i:02d}-trial-{trial}) ([question prompt](../docs/questions.md#q{i:02d})) — {state(r)}; {correct(r)}/2; {r["e2e_s"]:.2f}s.'
                for i, r in failures
            ] or ['All ten questions passed.']
            page += ['']
        matrix_cells = [link(name, path)]
        for i, task in enumerate(tasks, 1):
            parts = []
            for trial, mapping in enumerate(mappings, 1):
                r = mapping[mid, task['id']]
                t_rec = ttfts.get(f'{mid}|{task["id"]}|{trial}', {})
                tag = f'q{i:02d}-trial-{trial}'
                mark = ' ⚠' if r['verified'] and not r['passed'] else ''
                parts.append(f'T{trial}: ' + link(f'{correct(r)}/2{mark} · {r["e2e_s"]:.2f}s', f'{path}#{tag}'))
                if is_extra:
                    fullfile = 'dec2026-3models'
                    reason = notes.get(f'dec2026/trial{trial}/{mid}/{task["id"]}')
                    selector = f'`model == "{mid}"`, `task == "{task["id"]}"`, and `trial == {trial}`'
                else:
                    fullfile = 'third10' if trial == 3 else 'repeat10' if trial == 2 else 'original6' if i <= 6 else 'added4'
                    stage = 'third' if trial == 3 else 'repeat' if trial == 2 else 'added' if i > 6 else 'original6'
                    reason = notes.get(f'{stage}/{mid}/{task["id"]}') if stage != 'original6' else old_notes.get(mid + '/' + task['id'])
                    selector = f'`model == "{mid}"` and `task == "{task["id"]}"`'
                if not reason:
                    reason = ('All verification checks passed.' if r['verified'] else
                              'No valid answer.json was delivered; missing value checks indicate undelivered work, not independent factual errors.' if not any(c['name'] == 'answer.json is an object' and c['passed'] for c in r['checks']) else
                              'The submission failed the checks listed below.')
                ttft_line = (
                    f' · avg TTFT/req {t_rec["mean_request_ttft_s"]:.2f}s (1st turn {t_rec["first_turn_ttft_s"]:.2f}s)'
                    if t_rec else ''
                )
                page += [
                    f'<a id="{tag}"></a>',
                    f'## Q{i:02d} · Trial {trial}: {QUESTIONS[i - 1]}', '',
                    f'**{state(r)}** · correctness **{correct(r)}/2** · E2E **{r["e2e_s"]:.2f}s** · checks **{r["checks_passed"]}/{r["checks_total"]}**.', '',
                    f'Input {r["input_tps"]:.2f} tok/s · output {r["output_tps"]:.2f} tok/s{ttft_line} · {r["model_requests"]} model requests.', '',
                    f'Tokens read: {r["input_tokens"]:,} ({r["computed_input_tokens"]:,} uncached) · tokens generated: {r["output_tokens"]:,} ({r.get("reasoning_tokens", 0):,} thinking).', '',
                    str(reason), '',
                ]
                if r['error']:
                    page += ['Completion error:', '', '```text', r['error'], '```', '']
                failed = [c for c in r['checks'] if not c['passed']]
                if failed:
                    page += ['Failed checks:', ''] + ['- ' + c['name'] for c in failed] + ['']
                page += [
                    f'[Exact question & task prompt](../docs/questions.md#q{i:02d}) · [Full scored records: {fullfile}.jsonl.gz](../data/daily/{fullfile}.jsonl.gz?raw=1)', '',
                    f'In that JSONL file, select {selector} for every original check/detail and full expected/submitted answer. See [how to inspect raw data](../docs/data.md).', '',
                ]
                all_cases.append(dict(
                    model=mid,
                    question=f'Q{i:02d}',
                    task=task['id'],
                    trial=trial,
                    correctness_out_of_2=correct(r),
                    verified=r['verified'],
                    full_pass=r['passed'],
                    e2e_s=r['e2e_s'],
                    mean_request_ttft_s=t_rec.get('mean_request_ttft_s'),
                    first_turn_ttft_s=t_rec.get('first_turn_ttft_s'),
                    input_tok_s=r['input_tps'],
                    output_tok_s=r['output_tps'],
                    input_tokens=r['input_tokens'],
                    computed_input_tokens=r['computed_input_tokens'],
                    output_tokens=r['output_tokens'],
                    reasoning_tokens=r.get('reasoning_tokens', 0),
                    model_requests=r['model_requests'],
                    checks_passed=r['checks_passed'],
                    checks_total=r['checks_total'],
                    error=r['error'],
                    question_doc=f'docs/questions.md#q{i:02d}',
                    case_report=path + '#' + tag,
                    raw_file=f'data/daily/{fullfile}.jsonl.gz',
                ))
            matrix_cells.append('<br>'.join(parts))
        matrix.append(matrix_cells)
        (root / path).write_text('\n'.join(page))

    csv_file(root / 'results/summary.csv', summary)
    csv_file(root / 'results/per-question.csv', all_cases)

    # Compact task reference table in README so every question/task is immediately discoverable and hyperlinked.
    question_rows = [['Question', 'Task ID', 'Full passes (all runs)', 'What the task asks']]
    total_runs_per_q = model_count * trial_count
    for i, task in enumerate(tasks, 1):
        passes = sum(m[mod['id'], task['id']]['passed'] for m in mappings for mod in model_list)
        question_rows.append([
            link(f'Q{i:02d}: {QUESTIONS[i - 1]}', f'docs/questions.md#q{i:02d}'),
            f'<code>{html.escape(task["id"])}</code>',
            f'{passes}/{total_runs_per_q} ({100 * passes / total_runs_per_q:.0f}%)',
            html.escape(QUESTION_SUMMARIES[i - 1]),
        ])

    total_obs = 10 * model_count * trial_count
    env_line = (
        'All benchmarks were run locally on an **Apple M1 Max machine with 64 GB of RAM (unified memory)**. '
        'Original 10 models: macOS 26.6.2, Pi 1.4.0, GWS 0.22.5 (October 26–27, 2026). '
        'Added 3 models (Muse Glimmer 1.5, Qwen4 oQ4e, Qwen4 oQ6e): Pi 1.10.0, GWS 0.22.5 (December 26, 2026, America/Los_Angeles). All models/questions ran sequentially.'
        if extra_ids else
        'All benchmarks were run locally on an **Apple M1 Max machine with 64 GB of RAM (unified memory)**. macOS 26.6.2, Pi 1.4.0, GWS 0.22.5. Collected October 26–27, 2026 (America/Los_Angeles). All models/questions ran sequentially.'
    )

    readme = [
        '# Pi CLI + oMLX: local model benchmark results', '',
        f'**{model_count} models × ten daily tasks × {trial_count} trials = {total_obs} scored observations.** Public, compact results repository. No credentials or model weights. Earlier benchmark results are included as compressed downloads.', '',
        env_line, '',
        '## Overall model summary (quality, latency, TTFT, throughput, and token usage)', '',
        f'Sorted by **combined quality score across all {trial_count} trials (out of {10 * trial_count})**, highest first (ties broken by Trial #{trial_count} score, then collection order). Click any **Model** or **Quality score** to open its full pass/fail case report; click any per-question cell below to see exactly why a run passed or failed and what question was asked.', '',
        '- **Quality / Verified:** Full pass requires all task/source/artifact checks **and** normal completion within **600 seconds / 12 model requests**. Verified ignores completion-limit errors.',
        '- **Total E2E & Avg latency / task:** Wall-clock time across all 30 tasks per model (including tool execution, repairs, and failures; excluding model load, warmup, and grading).',
        '- **Avg TTFT / req & 1st-turn TTFT:** Native oMLX server `time_to_first_token` averaged across all model requests and across turn 1 of each task ([TTFT data](metadata/ttft-metrics.json.gz?raw=1)).',
        '- **Input / Output tok/s:** Token-weighted native engine speeds across all 30 tasks (input counts uncached prompt tokens only; output includes thinking/reasoning tokens).',
        '- **Avg tokens read / uncached / generated / requests per task:** Per-task averages across all 30 cases (`read` = total prompt tokens including prefix-cache hits; `uncached` = newly prefilled tokens; `gen` = completion tokens including thinking).', '',
        '*Scroll horizontally within each table to see all columns.*', '',
    ] + table(core_summary, numeric=True) + [
        '',
        '[Summary CSV](results/summary.csv) · [Per-question CSV](results/per-question.csv) · [Methodology](docs/methodology.md)', '',
        '## Per-trial breakdown (Trials #1–#3)', '',
        f'For the original 10 models, Trial #1 retains the original six questions plus four additions and Trials #2–#3 are fresh runs of all ten; for the December 2026 3-model cohort, all three trials are fresh runs of all ten. Click any **score /10** to jump directly to that trial’s failures.', '',
    ] + table(per_trial_table, numeric=True) + [
        '',
        '## Ten benchmark tasks', '',
        'Every column in the per-question matrix and every case page links directly to the exact prompt, CLI guide, and calendar/fixture definitions in [docs/questions.md](docs/questions.md).', '',
    ] + table(question_rows, numeric=False) + [
        '',
        '## Question correctness and runtime (click any result for pass/fail details)', '',
        f'Each cell shows all {trial_count} trials separately: **correctness /2 · E2E seconds**. **2/2** = all verification checks passed; **1/2** = at least one required content check passed; **0/2** = none. **⚠** = verified correct but completion failed, earning no /10 point. Every column header links to the exact question asked in [docs/questions.md](docs/questions.md); every trial entry links directly to the case report showing why it passed or failed, its TTFT/token metrics, failed checks, and raw JSONL record.', '',
    ] + table(matrix) + [
        '',
        f'[All {total_obs} per-question results CSV](results/per-question.csv) · [Exact questions and CLI guides](docs/questions.md)', '',
        '## Interpretation', '',
        '- In the December 2026 3-model addition (Pi 1.10.0), **Muse Glimmer 1.5** scored **29/30** (10/10, 9/10, 10/10) in **90:44** total E2E (181.5s avg/task, 15.38s avg TTFT/req, 1,876 avg tokens generated/task)—the highest score in the suite and 50+ minutes faster than all three Qwen3.8 27B dense variants. **Qwen4 oQ6e** (**23/30**, 44:29, 3.45s avg TTFT/req) and **Qwen4 oQ4e** (**22/30**, 36:17, 3.08s avg TTFT/req) outperformed all earlier MoE models while running at 307–370 input and 44–52 output tok/s.',
        '- Between Trials #1 and #2 of the original 10 models, full-pass outcomes matched on **72/100** pairs; those results are **not fully reproducible** at the per-question completion level.',
        '- Thirty expected references changed (file inventory, duplicates, Drive storage) between original Trials #1 and #2. Among 70 pairs with unchanged expected answers, **24 full-pass outcomes flipped**. Matching expected answers does not prove identical source/context inputs.',
        '- In original Trials #1 and #2, all three Qwen3.8 variants repeated **6/6 full passes** on the original six questions. Jundot verified **9/10** in both, but two correct Trial #2 artifacts hit completion limits, reducing its full score from **9 to 7**.',
        '- Several mathematically optimal backup plans failed the candidate inventory/metadata requirements. See case explanations before interpreting these as optimization failures.',
        '- These are small repeated samples. Existing model-specific MTP/DFlash2/engine/cache settings, Pi version difference between cohorts (1.4.0 vs 1.10.0), and shared laptop workload limit generalization.', '',
        '## Data and documentation', '',
        '- [Data layout, raw-data commands, and the size limit](docs/data.md)',
        '- [Methodology, scoring, timing, safety controls, and corrections](docs/methodology.md)',
        '- [Earlier benchmark suites and downloads](docs/history.md)',
        '- [Exact prompts, CLI guides, and both calendar windows](docs/questions.md)',
        '- [Environment](metadata/environment.json), [TTFT metrics](metadata/ttft-metrics.json.gz?raw=1), [completion audit](metadata/completion-audit.json), [reproducibility summary](metadata/reproducibility-summary.json)',
        '- [Credential review and artifact hashes](metadata/publication.json)', '',
        'The owner authorized public release of filenames and logs. Scored records retain local filenames and account/home-related answer metadata. Credentials and credential stores are excluded. Full duplicated tool/provider transcripts, scratch directories, runtime caches, source media, and model weights are omitted to keep this repository compact. Original scored result records remain available as lossless gzip downloads.', '',
        '## Regenerate or validate offline', '', '```sh', 'python3 scripts/report.py --render', 'python3 scripts/report.py --validate', '```', '',
        'These use Python’s standard library, saved files only, no inference/network calls, and no model-authored program execution. The archived benchmark harness is machine-specific experimental code. No license is assigned to personal data, third-party models, or model outputs by this repository.', '',
    ]
    (root / 'README.md').write_text('\n'.join(readme))
    extra_links = []
    if extra_ids:
        extra_links.append('- [December 2026 3-model addition, audit, and notes](docs/dec2026-3models.md)')
    if trial_count == 3:
        extra_links.append('- [Trial #3 collection, audit, and comparison](docs/trial-3.md)')
    if extra_links:
        readme_path = root / 'README.md'
        content = readme_path.read_text().replace(
            '- [Data layout, raw-data commands, and the size limit]',
            '\n'.join(extra_links) + '\n- [Data layout, raw-data commands, and the size limit]',
        )
        readme_path.write_text(content)
    return summary, all_cases


def validate(root):
    manifest, model_list, extra_ids = all_models(root)
    originals = load(root, 'metadata/original-summary.json.gz')
    ttfts = ttft_map(root)
    summary = list(csv.DictReader((root / 'results/summary.csv').open()))
    per = list(csv.DictReader((root / 'results/per-question.csv').open()))
    datasets = trials(root)
    trial_count = len(datasets)
    model_count = len(model_list)
    total_obs = 10 * model_count * trial_count
    assert len(summary) == model_count and len(per) == total_obs
    raw = {}
    for trial, dataset in enumerate(datasets, 1):
        assert len(dataset) == 10 * model_count
        for r in dataset:
            raw[r['model'], r['task'], trial] = r
    assert len(raw) == total_obs
    for row in per:
        trial_num = int(row['trial'])
        r = raw[row['model'], row['task'], trial_num]
        assert float(row['e2e_s']) == r['e2e_s']
        assert int(row['correctness_out_of_2']) == correct(r)
        assert row['verified'] == str(r['verified']) and row['full_pass'] == str(r['passed'])
        for field in ['checks_passed', 'checks_total', 'input_tokens', 'computed_input_tokens', 'output_tokens', 'model_requests']:
            assert int(row[field]) == r[field]
        assert int(row['reasoning_tokens']) == r.get('reasoning_tokens', 0)
        for published, original in [('input_tok_s', 'input_tps'), ('output_tok_s', 'output_tps')]:
            assert float(row[published]) == r[original]
        if ttfts:
            t_rec = ttfts[f"{row['model']}|{row['task']}|{trial_num}"]
            assert math.isclose(float(row['mean_request_ttft_s']), t_rec['mean_request_ttft_s'], rel_tol=1e-10)
            assert math.isclose(float(row['first_turn_ttft_s']), t_rec['first_turn_ttft_s'], rel_tol=1e-10)
    old = {r['model']: r for r in originals}
    dec2026_summary = {r['model']: r for r in load(root, 'metadata/dec2026-3models-summary.json.gz')} if extra_ids else {}
    for s in summary:
        mid = s['model']
        all_for_model = []
        trial_by_id = {}
        for trial in range(1, trial_count + 1):
            subset = [r for (m, _, tr), r in raw.items() if m == mid and tr == trial]
            for r in subset:
                all_for_model.append(r)
                trial_by_id[id(r)] = trial
            expected = stats(subset, ttfts, lambda _r, tr=trial: tr)
            for field in ('score', 'verified', 'total_e2e_s', 'mean_e2e_s', 'input_tokens', 'total_input_tokens',
                          'input_eval_s', 'output_tokens', 'output_eval_s', 'input_tok_s', 'output_tok_s'):
                assert math.isclose(float(s[f'trial_{trial}_{field}']), expected[field], rel_tol=1e-10)
            if ttfts:
                assert math.isclose(float(s[f'trial_{trial}_mean_request_ttft_s']), expected['mean_request_ttft_s'], rel_tol=1e-10)
                assert math.isclose(float(s[f'trial_{trial}_mean_first_turn_ttft_s']), expected['mean_first_turn_ttft_s'], rel_tol=1e-10)
            if mid in extra_ids:
                reference = dec2026_summary[mid][f'trial_{trial}']
                assert reference['attempted'] == 10 and reference['full'] == expected['score']
                for field, key in [('input_tok_s', 'input_tps'), ('output_tok_s', 'output_tps'), ('total_e2e_s', 'total_e2e_s')]:
                    assert math.isclose(expected[field], reference[key], rel_tol=1e-10)
            elif trial < 3:
                prefix = 'expanded10' if trial == 1 else 'repeat10'
                reference = old[mid]
                assert expected['score'] == reference[prefix + '_full']
                assert math.isclose(expected['input_tok_s'], reference[prefix + '_input_tps'], rel_tol=1e-10)
                assert math.isclose(expected['output_tok_s'], reference[prefix + '_output_tps'], rel_tol=1e-10)
            else:
                reference = next(r for r in load(root, 'metadata/trial-3-summary.json.gz') if r['model'] == mid)
                assert reference['attempted'] == 10 and reference['full'] == expected['score']
                for field, key in [('input_tok_s', 'input_tps'), ('output_tok_s', 'output_tps'), ('total_e2e_s', 'total_e2e_s')]:
                    assert math.isclose(expected[field], reference[key], rel_tol=1e-10)
        overall_expected = stats(all_for_model, ttfts, lambda r: trial_by_id[id(r)])
        assert int(s['combined_score']) == overall_expected['score']
        assert int(s['combined_verified']) == overall_expected['verified']
        assert math.isclose(float(s['combined_total_e2e_s']), overall_expected['total_e2e_s'], rel_tol=1e-10)
        assert math.isclose(float(s['mean_e2e_s']), overall_expected['mean_e2e_s'], rel_tol=1e-10)
        assert math.isclose(float(s['overall_input_tok_s']), overall_expected['input_tok_s'], rel_tol=1e-10)
        assert math.isclose(float(s['overall_output_tok_s']), overall_expected['output_tok_s'], rel_tol=1e-10)
        assert math.isclose(float(s['avg_input_tokens_per_task']), overall_expected['avg_input_tokens'], rel_tol=1e-10)
        assert math.isclose(float(s['avg_uncached_input_tokens_per_task']), overall_expected['avg_uncached_input_tokens'], rel_tol=1e-10)
        assert math.isclose(float(s['avg_output_tokens_per_task']), overall_expected['avg_output_tokens'], rel_tol=1e-10)
        assert math.isclose(float(s['avg_reasoning_tokens_per_task']), overall_expected['avg_reasoning_tokens'], rel_tol=1e-10)
        assert math.isclose(float(s['avg_requests_per_task']), overall_expected['avg_requests'], rel_tol=1e-10)
        if ttfts:
            assert math.isclose(float(s['mean_request_ttft_s']), overall_expected['mean_request_ttft_s'], rel_tol=1e-10)
            assert math.isclose(float(s['mean_first_turn_ttft_s']), overall_expected['mean_first_turn_ttft_s'], rel_tol=1e-10)
    if trial_count == 3:
        audit = load(root, 'metadata/trial-3-audit.json.gz')
        assert audit['passed'] and audit['scored_trials'] == 100 and not audit['failed_checks']
        assert audit['google_mutation_dispatches'] == 0
    if extra_ids:
        dec_audit = load(root, 'metadata/dec2026-3models-audit.json.gz')
        assert dec_audit['passed'] and dec_audit['scored_trials'] == 90 and not dec_audit['failed_checks']
        assert dec_audit['google_mutation_dispatches'] == 0
    rank = lambda r: (-int(r['combined_score']), -int(r[f'trial_{trial_count}_score']))
    assert summary == sorted(summary, key=rank)
    links = 0
    for p in [root / 'README.md', *sorted((root / 'docs').glob('*.md')), *sorted((root / 'cases').glob('*.md'))]:
        content = p.read_text()
        hrefs = re.findall(r'\[[^\]\n]*\]\(([^)]+)\)', content) + re.findall(r'href="([^"]+)"', content)
        for href in hrefs:
            url = urlsplit(html.unescape(href))
            if url.scheme or url.netloc:
                continue
            target = (p.parent / unquote(url.path)).resolve() if url.path else p
            assert target.is_relative_to(root) and target.exists(), (p, href)
            if url.fragment and target.suffix == '.md':
                text = target.read_text()
                ids = set(re.findall(r'<a id="([^"]+)"', text))
                ids.update(re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in re.findall(r'^#{1,6}\s+(.+)$', text, re.M))
                assert unquote(url.fragment) in ids, (p, href)
            links += 1
    for item in load(root, 'metadata/publication.json')['files']:
        raw_bytes = (root / item['path']).read_bytes()
        assert hashlib.sha256(raw_bytes).hexdigest() == item['sha256'], item['path']
    for p in root.rglob('*'):
        assert not p.is_symlink()
    print(json.dumps({'status': 'PASS', 'models': model_count, 'trials': trial_count, 'scored_observations': total_obs, 'portable_links': links,
                      'scores_and_weighted_metrics_match_originals': True, 'model_runs': 0}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--render', action='store_true')
    parser.add_argument('--validate', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    if args.render:
        render(root)
    if args.validate:
        validate(root)
