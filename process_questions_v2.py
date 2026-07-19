#!/usr/bin/env python3
"""Process and combine all question markdown files - Version 2 with better OCR cleaning."""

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
    # Remove common OCR artifacts - order matters!
    text = re.sub(r'ÍUOVeTÍlOW', '', text)
    text = re.sub(r'ÍUOVeTflOW', '', text)
    text = re.sub(r'fUOV@TÍlOW', '', text)
    text = re.sub(r'fUOV©FÍlOW', '', text)
    text = re.sub(r'fUOVCTÍlOW', '', text)
    text = re.sub(r'fUOVCTHIOW', '', text)
    text = re.sub(r'TUOVĐTHIOW', '', text)
    text = re.sub(r'TUOVGTflOW', '', text)
    text = re.sub(r'TUOVGTTIOW', '', text)
    text = re.sub(r'TUOVGTfIOW', '', text)
    text = re.sub(r'fuoverflow', '', text)
    text = re.sub(r'fuoverfloW', '', text)
    text = re.sub(r'fuoverflOW', '', text)
    text = re.sub(r'fuoVeffloW', '', text)
    text = re.sub(r'fuoverlow', '', text)
    text = re.sub(r'fuoverflow', '', text)

    # Remove progress bars and exam interface elements
    text = re.sub(r'There are \d+ questions[^\n]*', '', text)
    text = re.sub(r'Thøre anec2 quesiions[^\n]*', '', text)
    text = re.sub(r'n T T N n n n n I', '', text)
    text = re.sub(r'T T N n n n T Á I', '', text)
    text = re.sub(r'There are 20 questions[^\n]*', '', text)
    text = re.sub(r'Answer \d+ \(Choose \d+ answer\)', '', text)
    text = re.sub(r'Answer - \d+ \(Choose \d+ answer\)', '', text)
    text = re.sub(r'\(Choose 1 answer\)', '', text)
    text = re.sub(r'\[Q:.*?\]', '', text)
    text = re.sub(r'ÌQ:.*', '', text)
    text = re.sub(r'ÏQ:.*', '', text)
    text = re.sub(r'\[ÏQ:.*?\]', '', text)
    text = re.sub(r'\[lQ:.*?\]', '', text)
    text = re.sub(r'lee \[we\].*', '', text)
    text = re.sub(r'lee.*', '', text)
    text = re.sub(r'Back.*?exam', '', text)
    text = re.sub(r'n the exam.*', '', text)
    text = re.sub(r'` the exam.*', '', text)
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
    text = re.sub(r'EU0VtRft0WDDM.*', '', text)
    text = re.sub(r'Fu0vrtn0wt0w.*', '', text)
    text = re.sub(r'EU0vtnirupw.oom.*', '', text)
    text = re.sub(r'ngmnpmpm.*', '', text)
    text = re.sub(r'Ím.b..ấ.*', '', text)
    text = re.sub(r'EU0VERTH0W.*', '', text)
    text = re.sub(r'EU0VTIN0WCOM.*', '', text)
    text = re.sub(r'EU0VTIN0WENM.*', '', text)

    # Remove exam interface text
    text = re.sub(r'Bak.*', '', text)
    text = re.sub(r'2ek.*', '', text)
    text = re.sub(r'82k.*', '', text)
    text = re.sub(r'sóc.*', '', text)
    text = re.sub(r'mo.*', '', text)
    text = re.sub(r'Emm.*', '', text)
    text = re.sub(r'Ea.*', '', text)
    text = re.sub(r'Em\.s\.\.uI.*', '', text)
    text = re.sub(r'xRo I.*', '', text)
    text = re.sub(r'xAo\.I.*', '', text)
    text = re.sub(r'Ro.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„.*', '', text)
    text = re.sub(r'„RP.*', '', text)
    text = re.sub(r'A-\s*$', '', text)
    text = re.sub(r'\[259\].*', '', text)
    text = re.sub(r'\[199\].*', '', text)

    # Remove special characters and extra spaces
    text = re.sub(r'[-═~]{3,}', '', text)
    text = re.sub(r'\.\.\.+$', '', text)
    text = re.sub(r'___+', '', text)
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\([A-D]-\s*l', '(', text)
    text = re.sub(r'\([0-9]+\s*[A-Z]', '(', text)
    text = re.sub(r'U[D5][D5cB].*?\.', '', text)
    text = re.sub(r'U[58][5cB].*?\.', '', text)
    text = re.sub(r'\[ra.*?\]', '', text)
    text = re.sub(r'\(gra.*?\)', '', text)
    text = re.sub(r'\[gij.*?\]', '', text)
    text = re.sub(r'\[ara.*?\]', '', text)
    text = re.sub(r'\[ura.*?\]', '', text)
    text = re.sub(r'\(å.*?\)', '', text)
    text = re.sub(r'\(lạï\).*', '', text)
    text = re.sub(r'\[å.*?\]', '', text)
    text = re.sub(r'\[ng.*?\]', '', text)

    # Clean up option markers
    text = re.sub(r'\(8\s*-?\s*l', '', text)
    text = re.sub(r'\(6\s*-?\s*l', '', text)
    text = re.sub(r'\(3[ĐD]\s*-?\s*l', '', text)
    text = re.sub(r'\(J€\s*-?\s*l', '', text)
    text = re.sub(r'\(JD\s*-?\s*l', '', text)
    text = re.sub(r'UD[58]\s*[A-Z]\.', '', text)
    text = re.sub(r'U[58][D5][5cB]\s*[A-Z]\.', '', text)
    text = re.sub(r'UDc\s*[A-Z]\.', '', text)
    text = re.sub(r'UD8\s*[A-Z]\.', '', text)
    text = re.sub(r'UDnB\s*[A-Z]\.', '', text)
    text = re.sub(r'USC\s*[A-Z]\.', '', text)
    text = re.sub(r'USA\s*[A-Z]\.', '', text)
    text = re.sub(r'Usa\s*[A-Z]\.', '', text)
    text = re.sub(r'Us\s*[A-Z]\.', '', text)
    text = re.sub(r'Ue\s*[A-Z]\.', '', text)
    text = re.sub(r'U8\s*[A-Z]\.', '', text)
    text = re.sub(r'Us8\s*[A-Z]\.', '', text)
    text = re.sub(r'UHe\s*[A-Z]\.', '', text)
    text = re.sub(r'U8s5\s*[A-Z]\.', '', text)
    text = re.sub(r'UH5\s*[A-Z]\.', '', text)
    text = re.sub(r'UH[58]\s*[A-Z]\.', '', text)
    text = re.sub(r'UHce\s*[A-Z]\.', '', text)
    text = re.sub(r'UHp\s*[A-Z]\.', '', text)
    text = re.sub(r'U[58]c\s*[A-Z]\.', '', text)
    text = re.sub(r'U[58]p\s*[A-Z]\.', '', text)
    text = re.sub(r'IB\s*-?\s*l', '', text)
    text = re.sub(r'I6\s*-?\s*l', '', text)
    text = re.sub(r'I[35]\s*-?\s*l', '', text)
    text = re.sub(r'ImLi\s*[A-Z]\.', '', text)
    text = re.sub(r'UL1e\s*[A-Z]\.', '', text)
    text = re.sub(r'UHp\s*[A-Z]\.', '', text)
    text = re.sub(r'OL\s*[A-Z]\.', '', text)
    text = re.sub(r'OLi\s*[A-Z]\.', '', text)
    text = re.sub(r'Œ8\s*[A-Z]\.', '', text)
    text = re.sub(r'Œe\s*[A-Z]\.', '', text)
    text = re.sub(r'Ơ8\s*[A-Z]\.', '', text)
    text = re.sub(r'Ơe\s*[A-Z]\.', '', text)
    text = re.sub(r'Ơs\s*[A-Z]\.', '', text)
    text = re.sub(r'Ơ5\s*[A-Z]\.', '', text)
    text = re.sub(r'Ơc\s*[A-Z]\.', '', text)
    text = re.sub(r'Ơ[58]\s*[A-Z]\.', '', text)
    text = re.sub(r'Ơ5\s*[A-Z]\.', '', text)
    text = re.sub(r'D8\s*[A-Z]\.', '', text)
    text = re.sub(r'Dc\s*[A-Z]\.', '', text)
    text = re.sub(r'Dẽ\s*[A-Z]\.', '', text)
    text = re.sub(r'[58]8\s*[A-Z]\.', '', text)
    text = re.sub(r'[58]c\s*[A-Z]\.', '', text)
    text = re.sub(r'[58]p\s*[A-Z]\.', '', text)
    text = re.sub(r'[58][58]\s*[A-Z]\.', '', text)
    text = re.sub(r'@E\s*[A-Z]\.', '', text)
    text = re.sub(r'@G:\s*[A-Z]\.', '', text)
    text = re.sub(r'@1G:\s*[A-Z]\.', '', text)
    text = re.sub(r'\(å.*?\)', '', text)
    text = re.sub(r'\*\*\s*E\.\s*\*\*', '**B.**', text)  # Fix OCR of B
    text = re.sub(r'\*\*\s*E\.\*\*', '**B.**', text)
    text = re.sub(r'\*\*\s*[A-Z]\.\s*\*\*', '', text)  # Remove standalone answer markers from question

    # Clean up the rest
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'^\s*[\-_=]+\s*', '', text)
    text = re.sub(r'^\s*Y\s*[\-¬]+\s*', '', text)
    text = re.sub(r'^\s*W\s*X\s*[¬"]+\s*', '', text)
    text = re.sub(r'^\s*Em\.\s*', '', text)
    text = re.sub(r'^\s*\[Nm\]\s*', '', text)
    text = re.sub(r'^\s*#.*?#\s*', '', text)
    text = re.sub(r'^\s*#.*?\*\s*', '', text)
    text = re.sub(r'^\s*„.*', '', text)
    text = re.sub(r'^\s*\.\..*', '', text)
    text = re.sub(r'^\s*n.*', '', text)
    text = re.sub(r'^\s*W.*', '', text)
    text = re.sub(r'^\s*X.*', '', text)
    text = re.sub(r'^\s*Y.*', '', text)
    text = re.sub(r'^\s*5.*', '', text)
    text = re.sub(r'^\s*[\-_=].*', '', text)
    text = re.sub(r'^\s*`.*', '', text)
    text = re.sub(r'^\s*\*.*', '', text)
    text = re.sub(r'^\s*@.*', '', text)
    text = re.sub(r'^\s*[0-9]+\..*', '', text)
    text = re.sub(r'^\s*#.*', '', text)
    text = re.sub(r'^\s*\.\s*$', '', text)
    text = re.sub(r'^\s*$', '', text)

    text = text.strip()
    return text

def parse_question_block(block, file_source):
    """Parse a question block and extract question, options, and correct answer."""
    lines = block.strip().split('\n')
    lines = [l.strip() for l in lines if l.strip()]

    if not lines:
        return None

    question_text = ""
    options = {}
    correct_answer = None
    is_multi_choice = False

    i = 0
    while i < len(lines):
        line = lines[i]

        # Check for SINGLECHOICE or MULTICHOICE
        if 'SINGLECHOICE' in line or 'MULTICHOICE' in line:
            is_multi_choice = 'MULTICHOICE' in line
            i += 1
            continue

        # Check for answer marker like **B.**
        answer_match = re.search(r'\*\*([A-D])\.\*\*', line)
        if answer_match:
            correct_answer = answer_match.group(1)
            i += 1
            continue

        # Check for option patterns
        # Pattern 1: A. text, B. text, etc.
        option_match = re.match(r'^([A-D])\.\s*(.+)', line)
        if option_match:
            opt_letter = option_match.group(1)
            opt_text = option_match.group(2)
            options[opt_letter] = clean_text(opt_text)
            i += 1
            continue

        # Pattern 2: [A/B/C/D] text or (A) text
        bracket_match = re.match(r'^\[([A-D])\]\s*(.+)', line)
        if bracket_match:
            opt_letter = bracket_match.group(1)
            opt_text = bracket_match.group(2)
            options[opt_letter] = clean_text(opt_text)
            i += 1
            continue

        paren_match = re.match(r'^\(([A-D])\)\s*(.+)', line)
        if paren_match:
            opt_letter = paren_match.group(1)
            opt_text = paren_match.group(2)
            options[opt_letter] = clean_text(opt_text)
            i += 1
            continue

        # Pattern 3: _A. text or -A. text
        alt_match = re.match(r'^[-_]([A-D])\.\s*(.+)', line)
        if alt_match:
            opt_letter = alt_match.group(1)
            opt_text = alt_match.group(2)
            options[opt_letter] = clean_text(opt_text)
            i += 1
            continue

        # Otherwise, it's part of the question
        if question_text:
            question_text += " " + line
        else:
            question_text = line

        i += 1

    question_text = clean_text(question_text).strip()

    # Filter out garbage lines
    garbage_patterns = [
        r'^[\-_=]+$',
        r'^\s*$',
        r'^n$',
        r'^m$',
        r'^s$',
        r'^a$',
        r'^Y\s*[-¬]*$',
        r'^W\s*X\s*[¬"]+$',
        r'^\[Nm\]$',
        r'^#.*#$',
        r'Answer.*',
        r'^Back.*',
    ]

    for pattern in garbage_patterns:
        if re.match(pattern, question_text):
            return None

    # Clean options
    cleaned_options = {}
    for k, v in options.items():
        v = v.strip()
        if v and len(v) > 1:  # Skip single-char options
            cleaned_options[k] = v

    if question_text and len(question_text) > 5 and len(cleaned_options) >= 2:
        return {
            'question': question_text,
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
    text = re.sub(r'[^\w\sÀ-ɏ]', '', text)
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

    # Sort questions alphabetically by normalized question text
    unique_questions.sort(key=lambda x: normalize_question(x['question']))

    # Generate beautiful markdown
    output = """# MLN122 - Tổng Hợp Câu Hỏi Ôn Tập

> **Môn:** Kinh Tế Chính Trị Mác - Lênin
> **Nguồn:** Tổng hợp từ các bài kiểm tra và quiz
> **Tổng số câu:** {total}

---

""".format(total=len(unique_questions))

    for i, q in enumerate(unique_questions, 1):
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
