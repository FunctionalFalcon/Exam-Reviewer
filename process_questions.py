#!/usr/bin/env python3
"""Process and combine all question markdown files."""

import re
import os
from pathlib import Path

# List of question files to process
QUESTION_FILES = [
    "PT/18_mln122_q2_2_1514/18_mln122_q2_2_1514_questions.md",
    "PT/19_mln122_q2_3_1515/19_mln122_q2_3_1515_questions.md",
    "PT/20_mln122_q2_4_1531/20_mln122_q2_4_1531_questions.md",
    "PT/21_mln122_q2_5_2912/21_mln122_q2_5_2912_questions.md",
    "PT/28_mln122_q2_1_2187/28_mln122_q2_1_2187_questions.md",
    "PT/29_mln122_q1_6_1452/29_mln122_q1_6_1452_questions.md",
    "PT/30_mln122_q1_5_2835/30_mln122_q1_5_2835_questions.md",
    "PT/31_mln122_q1_3_1436/31_mln122_q1_3_1436_questions.md",
    "PT/32_mln122_q1_4_1437/32_mln122_q1_4_1437_questions.md",
    "PT/33_mln122_q1_1_1430/33_mln122_q1_1_1430_questions.md",
    "PT/34_mln122_sp_2025_bl3_quiz1_3799/34_mln122_sp_2025_bl3_quiz1_3799_questions.md",
    "PT/35_mln122_q2_6_2215/35_mln122_q2_6_2215_questions.md",
    "PT/36_mln122_sp_2025_bl3_quiz2_3830/36_mln122_sp_2025_bl3_quiz2_3830_questions.md",
    "Quiz/37_mln122_q1_su_2025_3942/37_mln122_q1_su_2025_3942_questions.md",
]

def clean_text(text):
    """Clean OCR noise from text."""
    # Remove common OCR artifacts
    text = re.sub(r'ÍUOVeTÍlOW', '', text)
    text = re.sub(r'ÍUOVeTflOW', '', text)
    text = re.sub(r'fUOV@TÍlOW', '', text)
    text = re.sub(r'fUOV©FÍlOW', '', text)
    text = re.sub(r'fuoverflow', '', text)
    text = re.sub(r'There are \d+ questions, and your progress of answering is[^\n]*', '', text)
    text = re.sub(r'Answer \d+ \(Choose \d+ answer\)', '', text)
    text = re.sub(r'Answer - \d+ \(Choose \d+ answer\)', '', text)
    text = re.sub(r'\(Choose 1 answer\)', '', text)
    text = re.sub(r'Back.*$', '', text)
    text = re.sub(r'Back.*?exam', '', text)
    text = re.sub(r'EU0VERPI0WG0M.*', '', text)
    text = re.sub(r'PU0WERP0WGOM.*', '', text)
    text = re.sub(r'PU0WERPOWGO0M.*', '', text)
    text = re.sub(r'EU0vttn0weoM.*', '', text)
    text = re.sub(r'EU0VEE0WG0M.*', '', text)
    text = re.sub(r'EU0VERHDWG0M.*', '', text)
    text = re.sub(r'EU0VIBA0WG0M.*', '', text)
    text = re.sub(r'FU0VERE0WOG0M.*', '', text)
    text = re.sub(r'U0VERILUWDDN.*', '', text)
    text = re.sub(r'FU0VERHO0W.COM.*', '', text)
    text = re.sub(r'FUNOVERFLOW.COM.*', '', text)
    text = re.sub(r'EU0VERTH0W.*', '', text)
    text = re.sub(r'EU0vtnirupw.oom.*', '', text)
    text = re.sub(r'EU0VtRft0WDDM.*', '', text)
    text = re.sub(r'Fu0vrtn0wt0w.*', '', text)
    text = re.sub(r'ngmnpmpm.*', '', text)
    text = re.sub(r'Ím.b..ấ.*', '', text)
    text = re.sub(r'mo.*', '', text)
    text = re.sub(r'Emm.*', '', text)
    text = re.sub(r'\*.*\*$', '', text)
    text = re.sub(r'82k.*', '', text)
    text = re.sub(r'2ek.*', '', text)
    text = re.sub(r'sóc.*', '', text)
    text = re.sub(r'\*\s*$', '', text)
    text = re.sub(r'\[Q:.*\]', '', text)
    text = re.sub(r'\[ÏQ:.*\]', '', text)
    text = re.sub(r'\[lQ:.*\]', '', text)
    text = re.sub(r'\[le.*', '', text)
    text = re.sub(r'lQ:.*', '', text)
    text = re.sub(r'ÏQ:.*', '', text)
    text = re.sub(r'lee \[we\].*', '', text)
    text = re.sub(r'lee \[we\]', '', text)
    text = re.sub(r'\]\s*$', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„RP.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'A-.*', '', text)
    text = re.sub(r'___*', '', text)
    text = re.sub(r'\.\.\..*', '', text)
    text = re.sub(r'Bak.*', '', text)
    text = re.sub(r'Ea.*', '', text)
    text = re.sub(r'xRo I.*', '', text)
    text = re.sub(r'xAo.I.*', '', text)
    text = re.sub(r'Ro.*', '', text)
    text = re.sub(r'Ea.*', '', text)
    text = re.sub(r'.*FUOVERFLOW.COM.*', '', text)
    text = re.sub(r'[-═]+', '', text)
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text

def parse_question_block(block, file_source):
    """Parse a question block and extract question, options, and correct answer."""
    lines = block.strip().split('\n')
    lines = [l.strip() for l in lines if l.strip()]

    if not lines:
        return None

    # Find the question line (usually the first non-option line)
    question_line = ""
    options = {}
    correct_answer = None
    is_multi_choice = False

    i = 0
    while i < len(lines):
        line = lines[i]

        # Check for correct answer marker
        answer_match = re.search(r'\*\*([A-D])\.\*\*', line)
        if answer_match:
            correct_answer = answer_match.group(1)
            i += 1
            continue

        # Check for SINGLECHOICE or MULTICHOICE
        if 'SINGLECHOICE' in line or 'MULTICHOICE' in line:
            is_multi_choice = 'MULTICHOICE' in line
            i += 1
            continue

        # Check if line starts with option letter
        option_match = re.match(r'^([A-D])\.\s*(.+)', line)
        if option_match:
            opt_letter = option_match.group(1)
            opt_text = option_match.group(2)
            options[opt_letter] = opt_text
            i += 1
            continue

        # Check for option patterns like "_A. text" or "(8 - lA. text"
        alt_option = re.match(r'^[_\(]?([A-D])\.?\s*(?:l\s*)?([^\(])', line)
        if alt_option:
            opt_letter = alt_option.group(1)
            opt_text = alt_option.group(2)
            options[opt_letter] = opt_text
            i += 1
            continue

        # Otherwise, it's part of the question
        if not option_match and not answer_match:
            question_line += " " + line

        i += 1

    question_line = clean_text(question_line).strip()

    # Clean options
    cleaned_options = {}
    for k, v in options.items():
        cleaned_options[k] = clean_text(v).strip()

    if question_line and cleaned_options:
        return {
            'question': question_line,
            'options': cleaned_options,
            'correct': correct_answer,
            'source': file_source,
            'multi': is_multi_choice
        }
    return None

def extract_questions_from_file(filepath):
    """Extract all questions from a markdown file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except:
        return []

    # Split by question headers
    blocks = re.split(r'\n---\n', content)

    questions = []
    file_source = Path(filepath).parent.name

    for block in blocks:
        if '## Question' in block:
            q = parse_question_block(block, file_source)
            if q:
                questions.append(q)

    return questions

def normalize_question(text):
    """Create a normalized version for deduplication."""
    # Remove punctuation, extra spaces, and normalize
    text = re.sub(r'[^\w\sÀ-ɏ]', '', text)  # Keep Vietnamese chars
    text = re.sub(r'\s+', ' ', text)
    return text.lower().strip()

def main():
    all_questions = []

    for filepath in QUESTION_FILES:
        if os.path.exists(filepath):
            questions = extract_questions_from_file(filepath)
            all_questions.extend(questions)
            print(f"Extracted {len(questions)} questions from {filepath}")

    print(f"\nTotal questions extracted: {len(all_questions)}")

    # Deduplicate
    seen = {}
    unique_questions = []

    for q in all_questions:
        norm = normalize_question(q['question'])
        if norm not in seen:
            seen[norm] = len(unique_questions)
            unique_questions.append(q)
        else:
            # If we've seen this question, keep the one with a known answer
            existing = unique_questions[seen[norm]]
            if not existing['correct'] and q['correct']:
                unique_questions[seen[norm]] = q

    print(f"Unique questions after dedup: {len(unique_questions)}")

    # Generate beautiful markdown
    output = """# MLN122 - Tổng Hợp Câu Hỏi Ôn Tập

> **Môn:** Kinh Tế Chính Trị Mác - Lênin
> **Nguồn:** Tổng hợp từ các bài kiểm tra và quiz

---

"""

    for i, q in enumerate(sorted(unique_questions, key=lambda x: normalize_question(x['question'])), 1):
        output += f"## Câu {i}\n\n"

        # Add question type indicator
        if q['multi']:
            output += "*_(Câu hỏi chọn nhiều đáp án)_*\n\n"

        output += f"{q['question']}\n\n"

        # Output options
        for opt_letter in ['A', 'B', 'C', 'D']:
            if opt_letter in q['options']:
                is_correct = q['correct'] == opt_letter
                marker = "**T**" if is_correct else " "
                output += f"- [{marker}] {q['options'][opt_letter]}\n"

        output += "\n---\n\n"

    # Write output
    output_path = "MLN122_TongHop_CauHoi.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(output)

    print(f"\nOutput written to: {output_path}")

    return unique_questions

if __name__ == "__main__":
    main()
