"""
Batch process all exam folders to convert images to markdown.
"""
import os
import sys
from pathlib import Path

# Add parent directory to path to import image_to_markdown
sys.path.insert(0, str(Path(__file__).parent))
from image_to_markdown import process_folder

def main():
    base_path = Path(__file__).parent
    folders_to_process = []

    # Find all subfolders with images
    for folder in base_path.iterdir():
        if folder.is_dir() and folder.name in ['FE', 'PT', 'Quiz']:
            print(f"\n{'='*50}")
            print(f"Scanning {folder.name} folder...")
            print(f"{'='*50}")

            for subfolder in sorted(folder.iterdir()):
                if subfolder.is_dir():
                    # Check if folder has images
                    has_images = any(
                        f.suffix.lower() in {'.jpg', '.jpeg', '.png'}
                        and f.name.startswith('img_')
                        for f in subfolder.iterdir()
                    )
                    # Check if already processed
                    md_file = subfolder / f"{subfolder.name}_questions.md"
                    if has_images:
                        if md_file.exists():
                            print(f"  [SKIP] {subfolder.name} (already processed)")
                        else:
                            folders_to_process.append(subfolder)
                            print(f"  [NEW] {subfolder.name}")

    print(f"\n{'='*50}")
    print(f"Total folders to process: {len(folders_to_process)}")
    print(f"{'='*50}\n")

    # Process each folder
    for i, folder in enumerate(folders_to_process, 1):
        print(f"[{i}/{len(folders_to_process)}] Processing: {folder.name}")
        try:
            process_folder(folder)
            print(f"  [OK] Done: {folder.name}")
        except Exception as e:
            print(f"  [ERROR] {e}")

    print(f"\n{'='*50}")
    print("All processing complete!")
    print(f"{'='*50}")

if __name__ == "__main__":
    main()
