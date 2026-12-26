"""CodeAlpha Task 3: Task Automation script.
Automates a repetitive task: organising files in a folder by type
(images, documents, videos, others) into subfolders.
Run: python task_automation.py <folder_path>
"""
import os
import shutil
import sys

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Documents": {".pdf", ".docx", ".txt", ".xlsx", ".pptx"},
    "Videos": {".mp4", ".mkv", ".mov"},
    "Audio": {".mp3", ".wav"},
}


def category_for(filename):
    ext = os.path.splitext(filename)[1].lower()
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Others"


def organise(folder):
    moved = 0
    for name in os.listdir(folder):
        src = os.path.join(folder, name)
        if not os.path.isfile(src):
            continue
        dest_dir = os.path.join(folder, category_for(name))
        os.makedirs(dest_dir, exist_ok=True)
        shutil.move(src, os.path.join(dest_dir, name))
        moved += 1
        print(f"Moved {name} -> {category_for(name)}/")
    print(f"Done. {moved} file(s) organised.")


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    organise(folder)
