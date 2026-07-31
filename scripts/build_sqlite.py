#!/usr/bin/env python3
import json, pathlib, sqlite3
root=pathlib.Path(__file__).resolve().parents[1]
out=root/'knowledge.sqlite'
if out.exists(): out.unlink()
con=sqlite3.connect(out)
for path in sorted((root/'data').glob('*.jsonl')):
    table=path.stem
    con.execute(f'CREATE TABLE "{table}" (row_id INTEGER PRIMARY KEY, json TEXT NOT NULL)')
    rows=[]
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.strip(): rows.append((line,))
    con.executemany(f'INSERT INTO "{table}"(json) VALUES (?)',rows)
con.commit(); con.close(); print(out)
