# Task 5: File Organizer

Automatically sorts files in a folder into category sub-folders such as
`Images`, `Docs`, `Videos`, `Music`, `Archives`, `Code`, and `Others`.

## Requirements
- Python 3.x (no external packages needed — uses only `os` and `shutil`)

## How to Run
```bash
python file_organizer.py
```

1. Enter the path of the folder you want to organize (or leave blank to use the current folder).
2. Choose whether to preview (dry run) the changes first.
3. Confirm to actually move the files.

## Example
Before:
```
Downloads/
├── photo.jpg
├── report.pdf
├── movie.mp4
├── song.mp3
```

After running the script:
```
Downloads/
├── Images/
│   └── photo.jpg
├── Docs/
│   └── report.pdf
├── Videos/
│   └── movie.mp4
├── Music/
│   └── song.mp3
```

## Notes
- Duplicate filenames are automatically renamed (e.g. `report_1.pdf`) instead of being overwritten.
- Sub-folders in the target directory are skipped (only loose files are organized).
- You can customize file extensions/categories by editing the `FILE_CATEGORIES` dictionary in `file_organizer.py`.
