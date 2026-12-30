#!/usr/bin/env python3
"""Byte-level privacy/sensitivity audit for this public repository.

Run from any working directory:

    ./tools/audit_public.py

The auditor scans every tracked working-tree file, including every XML part
inside the bundled XLSX files, for emails, private absolute paths, host/user
identifiers, internal references, secret-like material, UUIDs, unexpected link
domains, malformed JSON, and mismatched benchmark row counts. It exits 0 only
when the repository is clean.
"""
import csv
import json
import os
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
AUDITOR_REL = Path('tools/audit_public.py')
problems = []
all_links = Counter()
kpiq_hits = []

files = sorted(p for p in REPO.rglob('*') if p.is_file() and '.git' not in p.parts)
for p in REPO.rglob('*'):
    if '.git' in p.parts:
        continue
    rel = p.relative_to(REPO)
    if p.is_symlink():
        if rel == Path('docs/benchmarks/ocak/current'):
            target = p.readlink()
            if target.is_absolute() or not (p.parent / target).is_dir():
                problems.append(f'bad current alias target: {rel} -> {target}')
            continue
        problems.append(f'unexpected symlink: {rel} -> {p.readlink()}')
    if p.name.startswith('.') and (not rel.parts or rel.parts[0] != '.github') and p.name not in {'.gitignore', '.gitattributes', '.nojekyll'}:
        problems.append(f'hidden file found: {p}')

current = REPO / 'docs/benchmarks/ocak/current'
if not current.is_symlink():
    problems.append('missing stable alias docs/benchmarks/ocak/current')

pat_email = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
pat_abs = re.compile(r'(?<![\w:/])/(?:opt|home|tmp|etc|usr|var|srv|mnt|run)/')
# Host/user identifiers are private; supply them only through the local
# environment when running the auditor privately. The published tool never
# embeds fleet hostnames, usernames, or domain fragments.
private_host_pattern = os.environ.get('LLM_FLEET_PRIVATE_HOST_PATTERN')
pat_host = re.compile(private_host_pattern, re.I) if private_host_pattern else None
pat_internal = re.compile(
    r'(?i)(?:\bops/|conf\.d|runbook|NEXT-SESSION|ranking-canonical|combined_benchmarks|'
    r'fleet-pick|ranking_common|EVAL-HARNESS|llama-cpp|system-ops|bench-sweep|'
    r'\.bak\b|config_all|weight[s]? deleted|sha256 receipt|\bowner\b|\boperator\b|'
    r'§|ses_[A-Za-z0-9]|\brev\d+\b|b1\d{4}\b|d6de816)'
)
pat_secret = re.compile(
    r'(?i)(?:password|passwd|api[_-]?key|bearer\s|ghp_|github_pat_|hf_[A-Za-z0-9]{10,}|'
    r'sk-[A-Za-z0-9]{8,}|-----BEGIN [A-Z ]*PRIVATE KEY|aws_secret)'
)
pat_ip = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
pat_link = re.compile(r'https?://[^\s<>"\')]+')
pat_uuid = re.compile(r'\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b')
pat_token = re.compile(r'(?i)\btoken\b')

expected_domains = {
    'creativecommons.org', 'kpiq.github.io', 'www.w3.org', 'github.com',
    'schemas.openxmlformats.org', 'purl.org', 'openxmlformats.org',
    '127.0.0.1:17600',
}

texts = {}
for p in files:
    rel = p.relative_to(REPO)
    if rel == AUDITOR_REL:
        # The auditor necessarily contains the sensitive-material patterns it
        # searches for; scanning its own source would only self-report those.
        continue
    if p.suffix == '.xlsx':
        with zipfile.ZipFile(p) as z:
            texts[str(rel) + '::filelist'] = '\n'.join(z.namelist())
            for info in z.infolist():
                data = z.read(info.filename)
                try:
                    txt = data.decode('utf-8')
                except UnicodeDecodeError:
                    txt = data.decode('latin-1')
                texts[f'{rel}::{info.filename}'] = txt
    else:
        texts[str(rel)] = p.read_text(encoding='utf-8')

for name, txt in texts.items():
    if pat_email.search(txt):
        problems.append(f'{name}: email-like match {pat_email.findall(txt)[:5]}')
    if pat_abs.search(txt):
        problems.append(f'{name}: absolute path match {pat_abs.findall(txt)[:5]}')
    if pat_host and pat_host.search(txt):
        problems.append(f'{name}: host/user match {pat_host.findall(txt)[:5]}')
    scan_txt = txt.replace('lm-eval-harness', 'lm-eval')
    # Public upstream build tags (llama.cpp bNNNNN / Ocak vX.Y.Z) are
    # intentional result-condition symbols, not internal paths or PII.
    # Narrow allowlist only for these version tokens (owner-approved
    # 2026-12-24); every other internal pattern stays strict.
    scan_txt = re.sub(r'\bb1\d{4}\b', '<public-build>', scan_txt)
    scan_txt = re.sub(r'\bv\d+\.\d+\.\d+\b', '<public-version>', scan_txt)
    # Sanitized benchmark model outputs are generated prose/code; common
    # English words like "operator" there are model text, not internal-role
    # references. Keep the internal-term gate for everything else.
    name_parts = Path(name).parts
    if (name_parts[:3] == ('docs', 'benchmarks', 'ocak')
            and 'logs' in name_parts and name.endswith('.log.run')):
        scan_txt = re.sub(r'\boperator\b', '<model-word>', scan_txt)
    if pat_internal.search(scan_txt):
        problems.append(f'{name}: internal-term match {pat_internal.findall(scan_txt)[:10]}')
    if pat_secret.search(txt):
        problems.append(f'{name}: secret-like match {pat_secret.findall(txt)[:5]}')
    ip_txt = txt.replace('127.0.0.1', '<loopback>')
    if pat_ip.search(ip_txt):
        problems.append(f'{name}: IPv4-like match {pat_ip.findall(ip_txt)[:5]}')
    if pat_uuid.search(txt):
        problems.append(f'{name}: UUID-like match {pat_uuid.findall(txt)[:3]}')
    for link in pat_link.findall(txt):
        all_links[link] += 1
    for m in re.finditer(r'\bkpiq\b', txt, flags=re.I):
        s = max(0, m.start() - 30)
        e = min(len(txt), m.end() + 30)
        kpiq_hits.append((name, txt[s:e].replace('\n', ' ')))

for link in all_links:
    dom = re.sub(r'^https?://', '', link).split('/')[0].lower()
    if dom not in expected_domains:
        problems.append(f'unexpected link domain: {link}')

# Ocak benchmark bundles: validate every timestamped publication.
for bundle in sorted((REPO / 'docs/benchmarks/ocak').glob('????-??-??')):
    for name in ('config.json', 'environment.json', 'prompts.json'):
        try:
            json.loads((bundle / name).read_text(encoding='utf-8'))
        except Exception as e:
            problems.append(f'{bundle.name}/{name}: invalid JSON: {e}')
    try:
        with (bundle / 'summary.csv').open(newline='', encoding='utf-8') as f:
            summary_rows = list(csv.DictReader(f))
        with (bundle / 'runs.csv').open(newline='', encoding='utf-8') as f:
            run_rows = list(csv.DictReader(f))
        expected_runs = sum(int(row['runs_ok']) for row in summary_rows)
        if len(run_rows) != expected_runs:
            problems.append(
                f'{bundle.name}: runs.csv has {len(run_rows)} rows, expected {expected_runs}'
            )
    except Exception as e:
        problems.append(f'{bundle.name}: benchmark CSV validation failed: {e}')

# XLSX structure checks
for xlsx in sorted(REPO.rglob('*.xlsx')):
    with zipfile.ZipFile(xlsx) as z:
        for m in z.namelist():
            if any(x in m.lower() for x in ('comment', 'externallink', 'customxml', 'drawing', 'vba', 'hidden')):
                problems.append(f'{xlsx.relative_to(REPO)}: suspicious XLSX part: {m}')

# Local ranking edition must carry the modernized 5-set + per-cell condition
# symbols (2026-12-24); prevents silently republishing a stale edition.
local_html = REPO / 'docs/rankings/local/fleet-ranking-quality.html'
if local_html.is_file():
    local_txt = local_html.read_text(encoding='utf-8')
    for required in ('<th>IFBench</th>', '<th>GPQA-D</th>', '<th>AIME25/26</th>',
                     '<th>LCB v6</th>', 'class="cov"', 'class="cond"',
                     'M+', 'D+', 'M−', 'M◇', 'M·', 'AAII v5.1'):
        if required not in local_txt:
            problems.append(f'local ranking missing modernized marker: {required}')
    if '<th>HumanEval+</th>' in local_txt:
        problems.append('local ranking still has retired HumanEval+ header')

print(f'Repository: {REPO}')
print(f'Files audited: {len(files)} repository files, {len(texts)} text/XML payloads')
print('Links/domains:', dict(all_links))
print('kpiq contexts (expected public identity only):')
for name, ctx in kpiq_hits:
    print(' ', name, '::', ctx)
print('token-word occurrences:', sum(len(pat_token.findall(txt)) for txt in texts.values()))

if problems:
    print('\nPROBLEMS:')
    for p in problems:
        print(' -', p)
    sys.exit(1)
print('\nAUDIT PASS: zero sensitive/PII hits')
