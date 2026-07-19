#!/usr/bin/env python3
"""Compare source answers with script answers."""
import re
from pathlib import Path

# Source answers from data.md files
source_answers = {
    'PT/18': ['c', 'd', 'b', 'a', 'b', 'b', 'c', 'a', 'b', 'c', 'a', 'a', 'd', 'b', 'b', 'c', 'b', 'a', 'b', 'd'],
    'PT/19': ['a', 'b', 'c', 'd', 'd', 'd', 'b', 'd', 'b', 'c', 'b', 'b', 'c', 'a', 'c', 'd', 'c'],
    'PT/20': ['a', 'd', 'a', 'b', 'd', 'a', 'd', 'c', 'd', 'b', 'c', 'b', 'a', 'c', 'b', 'c', 'b', 'a', 'd', 'd'],
    'PT/21': ['a', 'a', 'b', 'a', 'b', 'a', 'c', 'c', 'a', 'a', 'c', 'd', 'a', 'c', 'b', 'b', 'b', 'd', 'd', 'b'],
    'PT/28': ['b', 'c', 'b', 'c', 'c', 'c', 'b', 'b', 'c', 'a', 'a', 'b', 'a', 'd', 'b', 'c', 'a', 'b', 'c', 'd'],
    'PT/29': ['c', 'b', 'd', 'c', 'a', 'a', 'c', 'b', 'b', 'a', 'a', 'b', 'c', 'c', 'c', 'c', 'c', 'd', 'c', 'd'],
    'PT/30': ['b', 'd', 'a', 'a', 'a', 'a', 'a', 'd', 'c', 'a', 'b', 'd', 'b', 'c', 'c', 'c', 'd', 'd', 'b', 'c'],
    'PT/31': ['c', 'a', 'a', 'c', 'd', 'd', 'd', 'b', 'c', 'a', 'c', 'c', 'd', 'b', 'b', 'd', 'a', 'c', 'a', 'd'],
    'PT/32': ['b', 'c', 'c', 'b', 'a', 'a', 'a', 'a', 'b', 'a', 'a', 'a', 'c', 'a', 'b', 'b', 'c', 'c', 'a'],
    'PT/33': ['a', 'd', 'a', 'a', 'b', 'd', 'd', 'b', 'b', 'c', 'a', 'a', 'b', 'c', 'c', 'd', 'b', 'c', 'b', 'a'],
    'PT/34': ['c', 'c', 'b', 'c', 'b', 'd', 'a', 'd', 'd', 'a', 'b', 'a', 'a', 'c', 'd', 'a', 'b', 'd', 'b', 'a'],
    'PT/35': ['a', 'b', 'a', 'c', 'a', 'b', 'b', 'b', 'a', 'a', 'c', 'd', 'b', 'c', 'a', 'c', 'd', 'c', 'd', 'a'],
    'PT/36': ['c', 'a', 'd', 'd', 'b', 'd', 'd', 'a', 'd', 'c', 'd', 'b', 'd', 'a', 'a', 'd'],
    'Quiz/37': ['c', 'b', 'd', 'd', 'b', 'c', 'a', 'b', 'c', 'd', 'b', 'b', 'b', 'b', 'c', 'd', 'a', 'd', 'a'],
}

# Read script and extract questions with their answers
script = Path('process_questions_v3.py').read_text(encoding='utf-8')

# Source mappings
source_map = {
    'PT/18': (53, 113),      # line numbers in script
    'PT/19': (114, 165),
    'PT/20': (166, 214),
    'PT/21': (215, 248),
    'PT/28': (249, 282),
    'PT/29': (283, 337),
    'PT/30': (338, 371),
    'PT/31': (372, 405),
    'PT/32': (406, 421),
    'PT/33': (422, 440),
    'PT/34': (441, 513),
    'PT/35': (514, 571),
    'PT/36': (572, 632),
    'Quiz/37': (633, 690),
}

# Extract questions from script
lines = script.split('\n')

mismatches = []

for source, (start_line, end_line) in source_map.items():
    print(f"\n=== Checking {source} ===")
    script_section = '\n'.join(lines[start_line:end_line])

    # Find all question tuples
    pattern = r'\("(.+?)",\s*\{[^}]+\},\s*"([A-D])"\)'
    matches = re.findall(pattern, script_section, re.DOTALL)

    source_ans = source_answers.get(source, [])

    for i, (q_text, script_ans) in enumerate(matches):
        source_ans_letter = source_ans[i] if i < len(source_ans) else '?'
        script_ans_lower = script_ans.lower()

        if source_ans_letter != '?' and source_ans_letter != script_ans_lower:
            mismatches.append({
                'source': source,
                'q_num': i + 1,
                'source_ans': source_ans_letter,
                'script_ans': script_ans_lower,
                'question': q_text[:100]
            })
            print(f"  MISMATCH Q{i+1}: source={source_ans_letter}, script={script_ans_lower}")
            try:
                print(f"    Q: {q_text[:80]}")
            except:
                print(f"    Q: (unicode text)")

print(f"\n\n=== SUMMARY ===")
print(f"Total mismatches found: {len(mismatches)}")
for m in mismatches:
    print(f"  {m['source']} Q{m['q_num']}: source={m['source_ans']}, script={m['script_ans']}")
