"""Recompute transcript structure and whitespace repetition. Python 3, no dependencies."""
from pathlib import Path
from collections import Counter
import csv
import json

root = Path(__file__).resolve().parent
rows = [json.loads(line) for line in (root / 'conversation.jsonl').read_text().splitlines()]
roles = Counter(r['role'] for r in rows)
calls = Counter(status for r in rows for _, status in r['calls'])
assert roles == {'User': 3, 'System': 1, 'Assistant': 451}
assert calls == {'DONE': 599, 'FAILED': 6}
assert rows[-1]['role'] == 'Assistant' and not rows[-1]['calls']
print('Entries by role:', dict(roles))
print('Tool headings:', dict(calls))
words = (root / 'reply-masked.txt').read_text().split()
assert len(words) == 40643 and len(set(words)) == 2841
print('Words:', len(words), 'Distinct:', len(set(words)))
for n in (2, 4, 8, 16, 32):
    counts = Counter(zip(*(words[i:] for i in range(n))))
    print(n, 'words: distinct sequences', len(counts), 'most frequent count', max(counts.values()))
    if n == 4:
        assert len(counts) == 12124 and max(counts.values()) == 1637
        assert counts[('Then', 'wait.', 'Then', 'final.')] == 803
with (root / 'repetition-windows.csv').open() as stream:
    windows = list(csv.DictReader(stream))
assert len(windows) == 63
peak = max(windows, key=lambda r: int(r['max_4gram_count']))
print('Peak original-text window:', peak)
