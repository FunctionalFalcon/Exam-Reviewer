#!/usr/bin/env python3
"""Check answers from source data.md files."""
import re
from pathlib import Path

def parse_source(folder):
    """Parse a single data.md file and return list of answers."""
    data_file = Path(folder) / 'data.md'
    if not data_file.exists():
        return []

    content = data_file.read_text(encoding='utf-8')

    # Split by question headers
    sections = re.split(r'^# Question \d+$', content, flags=re.MULTILINE)

    answers = []
    for section in sections[1:]:  # Skip first empty part
        lines = section.strip().split('\n')
        # Find all "number: letter" patterns
        entries = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            match = re.match(r'^(\d+):\s*([a-z])\s*$', line)
            if match:
                num = int(match.group(1))
                letter = match.group(2)
                entries.append((num, letter))

        # Take the answer with the highest number (latest/corrected answer)
        if entries:
            # Check if highest number is > 4 (meaning it's a correction)
            # For quiz-type questions, highest number wins
            entries.sort(key=lambda x: x[0], reverse=True)
            answers.append(entries[0][1])

    return answers

# Parse all sources
sources = {
    'PT/18_mln122_q2_2_1514': [],
    'PT/19_mln122_q2_3_1515': [],
    'PT/20_mln122_q2_4_1531': [],
    'PT/21_mln122_q2_5_2912': [],
    'PT/28_mln122_q2_1_2187': [],
    'PT/29_mln122_q1_6_1452': [],
    'PT/30_mln122_q1_5_2835': [],
    'PT/31_mln122_q1_3_1436': [],
    'PT/32_mln122_q1_4_1437': [],
    'PT/33_mln122_q1_1_1430': [],
    'PT/34_mln122_sp_2025_bl3_quiz1_3799': [],
    'PT/35_mln122_q2_6_2215': [],
    'PT/36_mln122_sp_2025_bl3_quiz2_3830': [],
    'Quiz/37_mln122_q1_su_2025_3942': [],
}

for folder in sources.keys():
    sources[folder] = parse_source(folder)

# Print results
for folder, answers in sources.items():
    print(f"{folder}: {answers}")
