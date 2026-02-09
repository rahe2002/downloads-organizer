from pathlib import Path
import shutil

# 1) Alegem folderul de organizat
DOWNLOADS = Path.home() / "Downloads"

# 2) Harta extensii --> folder
EXT_TO_FOLDER = {
    ".pdf": "PDF",
    ".doc": "Docs", ".docx": "Docs", ".txt": "Docs", ".rtf": "Docs", ".odt": "Docs",
     # images
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images", ".gif": "Images", ".webp": "Images",

    # videos
    ".mp4": "Videos", ".mkv": "Videos", ".avi": "Videos", ".mov": "Videos",

    # audio
    ".mp3": "Audio", ".wav": "Audio", ".m4a": "Audio", ".flac": "Audio",

    # archives
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives", ".tar": "Archives", ".gz": "Archives",

    # code
    ".py": "Code", ".js": "Code", ".html": "Code", ".css": "Code", ".json": "Code", ".xml": "Code",
}

def ensure_folder(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)

def move_file(src: Path, dst_folder: Path) -> None:
    ensure_folder(dst_folder)

    dst = dst_folder / src.name
    if dst.exists():
        stem = src.stem
        suffix = src.suffix
        i = 1
        while True:
            candidate = dst_folder / f"{stem}_{i}{suffix}"
            if not candidate.exists():
                dst = candidate
                break
            i += 1
    shutil.move(str(src), str(dst))

def main() -> None:
    if not DOWNLOADS.exists():
        print(f"Folderul nu exista : {DOWNLOADS}")
        return

    moved = 0
    skipped = 0

    for item in DOWNLOADS.iterdir():
        #ignoram folderele
        if item.is_dir():
            skipped += 1
            continue

        ext = item.suffix.lower()
        target_name = EXT_TO_FOLDER.get(ext, "Other")
        target_folder = DOWNLOADS / target_name

        #evita sa mute daca deja e in folderul potrivit
        if item.parent == target_folder:
            skipped +=1
            continue

        move_file(item, target_folder)
        moved += 1

    print(f"Gata. Mutate: {moved}, sarite: {skipped}")

if __name__ == "__main__":
    main()