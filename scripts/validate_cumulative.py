#!/usr/bin/env python3
import json, pathlib, sys, hashlib
root=pathlib.Path(__file__).resolve().parents[1]
man=json.loads((root/'manifest.json').read_text(encoding='utf-8'))
count=sum(1 for x in (root/'data/sources.jsonl').read_text(encoding='utf-8').splitlines() if x.strip())
if count != man['counts']['sources']:
    raise SystemExit(f"source count mismatch: {count} != {man['counts']['sources']}")
if count < man['lineage']['parent_source_count']:
    raise SystemExit('REGRESSION: source count below parent')
rows=[json.loads(x) for x in (root/'data/sources.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
dois=[r['doi'].lower() for r in rows if r.get('doi')]
if len(dois)!=len(set(dois)): raise SystemExit('duplicate DOI')
print('OK',count,'sources; no DOI duplicates; no regression')
