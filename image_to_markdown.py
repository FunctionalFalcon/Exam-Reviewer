"""
OCR Script: Convert exam images to markdown files
Usage: python image_to_markdown.py [folder_path]
"""

import os
import sys
import pytesseract
from PIL import Image
import re
import json
from pathlib import Path

# Configure Tesseract path
TESSERACT_PATHS = [
    r"C:\Program Files\tesseract-ocr\tesseract.exe",
    os.path.expanduser("~/AppData/Local/tesseract-ocr/tesseract.exe"),
]

for path in TESSERACT_PATHS:
    if os.path.exists(path):
        pytesseract.pytesseract.tesseract_cmd = path
        print(f"Using Tesseract at: {path}")
        break

def ocr_image(image_path):
    """Extract text from an image using Tesseract OCR with Vietnamese language."""
    try:
        img = Image.open(image_path)
        # Set tessdata directory to user AppData folder where we installed vie.traineddata
        tessdata_dir = os.path.join(os.environ['USERPROFILE'], 'AppData', 'Local', 'tesseract-ocr', 'tessdata')
        # Set environment variable for tessdata
        os.environ['TESSDATA_PREFIX'] = tessdata_dir
        # Use Vietnamese language for better accuracy with Vietnamese text
        text = pytesseract.image_to_string(img, lang='vie', config='--psm 6')
        return text
    except Exception as e:
        print(f"Error processing {image_path}: {e}")
        return None

def format_question_text(text):
    """Format the OCR text into clean markdown format."""
    if not text:
        return None

    lines = text.strip().split('\n')
    formatted_lines = []
    answer_letters = ['a', 'b', 'c', 'd', 'e']
    answer_counter = 0

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Skip watermark artifacts
        if line.lower() in ['fuoverflow', 'fuoverflow ›', 'fu0verflow', 'fu0verldw.eg0m:']:
            continue

        # Skip garbled footer text
        if line.startswith("'") and ('Ro' in line or 'u0v' in line or 'Tu0v' in line):
            continue
        if line.startswith('F') and '0' in line and ('W' in line or 'D' in line):
            continue
        if line.startswith('PE') or line.startswith('PEAIU') or line.startswith('Fo'):
            continue

        # Clean up common OCR errors
        line = re.sub(r'[|]', 'l', line)  # Fix common OCR misreads
        line = re.sub(r'›', '', line)  # Remove special characters

        # If line looks like an answer choice (short line, possibly starting with letter)
        stripped = line.strip()
        if stripped and stripped.lower() in answer_letters:
            formatted_lines.append(f"**{stripped.upper()}.** ")  # Mark as answer choice
            answer_counter += 1
        elif stripped:
            formatted_lines.append(line)
            answer_counter = 0  # Reset counter when we hit question text
        else:
            formatted_lines.append(line)

    return '\n'.join(formatted_lines)

def process_folder(folder_path, output_file=None):
    """Process all images in a folder and create markdown output."""
    folder_path = Path(folder_path)

    if not folder_path.exists():
        print(f"Folder not found: {folder_path}")
        return

    # Find all image files
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
    image_files = sorted([
        f for f in folder_path.iterdir()
        if f.suffix.lower() in image_extensions and f.name.startswith('img_')
    ])

    if not image_files:
        print(f"No images found in {folder_path}")
        return

    print(f"Found {len(image_files)} images in {folder_path.name}")

    # Create markdown content
    markdown_content = []
    markdown_content.append(f"# {folder_path.name}")
    markdown_content.append(f"\n*Processed from {len(image_files)} images*\n")

    for i, img_file in enumerate(image_files, 1):
        print(f"  Processing image {i}/{len(image_files)}: {img_file.name}")
        text = ocr_image(img_file)
        formatted_text = format_question_text(text)

        if formatted_text:
            markdown_content.append(f"\n---\n")
            markdown_content.append(f"## Question {i}\n")
            markdown_content.append(formatted_text)
            markdown_content.append("\n")

    # Save markdown file
    if output_file is None:
        output_file = folder_path / f"{folder_path.name}_questions.md"

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(markdown_content))

    print(f"Saved to: {output_file}")
    return output_file

def main():
    if len(sys.argv) > 1:
        folder_path = sys.argv[1]
    else:
        folder_path = Path(__file__).parent

    process_folder(folder_path)

if __name__ == "__main__":
    main()
