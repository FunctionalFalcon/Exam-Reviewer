# Exam Reviewer

An interactive exam viewer for studying FU-Overflow questions. Load a folder of exam images and review answers with an intuitive interface.

## Origin

This project was originally created by [emanh1](https://github.com/emanh1) for FU-Overflow exam questions. It was later rewritten and enhanced with additional features using Claude Code.

## Features

### Core Features
- **Folder-based organization** - Browse and organize exam questions by folder (Obsidian-style vault sidebar)
- **Horizontal question bar** - Quick navigation between questions with read/unread status
- **Image viewer with zoom/pan** - Mouse wheel to zoom, drag to pan, supports touch gestures
- **Answer panel** - Shows correct answer based on community votes with breakdown statistics
- **Results overview** - View summary of all questions with read status and answer distribution
- **Self-test mode** - When answers are hidden, clicking any answer button reveals the correct answer for self-assessment

### Keyboard Shortcuts
| Key | Action |
|-----|--------|
| `←` / `→` | Navigate between questions |
| `+` / `-` | Zoom in/out |
| `0` | Reset zoom |
| `Space` | Mark question as read |
| `H` | Toggle answer visibility |
| `1-6` | Quick jump to question |

### Sidebar Features
- **Resizable folders** - Drag the edge of the folder tree to resize
- **Resizable answer panel** - Drag the left edge of the answer panel to resize
- **Active folder highlighting** - Current folder is highlighted with accent color
- **Folder search** - Filter folders by name

## How to Use

1. **Prepare your exam folder**:
   ```
   YourExamFolder/
   ├── data.json          # Contains question metadata and answers
   ├── img_001.jpg        # Question images (naming: img_XXX.ext)
   ├── img_002.jpg
   └── ...
   ```

2. **data.json format**:
   ```json
   {
     "images": [
       {
         "filename": "img_001.jpg",
         "comments": [
           {"content": "a"},
           {"content": "A"},
           {"content": "a"},
           {"content": "b"}
         ]
       }
     ]
   }
   ```
   The `comments` array contains community answers used to determine the most popular answer.

3. **Load the folder**:
   - Click "Load Folder" in the top bar
   - Select a folder containing `data.json` and images
   - Browse through questions using the horizontal question bar or arrow keys

## Files

- **exam-viewer.html** - Original version with full interactive features (select answers)
- **exam-viewer-read-only.html** - Read-only version for reviewing answers only

## Credits

- **Original author**: [emanh1](https://github.com/emanh1)
- **Rewritten with Claude Code**: [FunctionalFalcon](https://github.com/FunctionalFalcon)

## License

MIT License
