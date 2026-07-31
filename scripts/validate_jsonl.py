#!/usr/bin/env python3
import json, pathlib, sys
root=pathlib.Path(__file__).resolve().parents[1]
errors=[]
for path in sorted((root/'data').glob('*.jsonl')):
    for n,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        if not line.strip(): continue
        try: json.loads(line)
        except Exception as e: errors.append(f"{path.name}:{n}: {e}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("JSONL syntax valid")
