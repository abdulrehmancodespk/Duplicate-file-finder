# Duplicate File Finder

A small Python program that finds duplicate files in a folder by comparing file content, not file names.

## How it works

- Asks which folder to scan (press Enter for the test folder)
- Scans the files in the folder using `pathlib`
- Calculates a hash of each file's content using `hashlib`
- Groups files by hash using a dictionary — files with the same hash have the same content, even if their names are different
- Prints a report: files scanned, duplicate groups found, and total wasted space in bytes, KB and MB
- Report only: the program never deletes anything

## Why hash, not size?

Two different files can have the same size but different content. A hash is calculated from the full content, so the same hash means the same file content.

## Example output

Test folder: 5 files scanned, 2 duplicate groups, 73 bytes wasted.

My real Downloads folder: 11 files scanned, 1 duplicate group found (the same installer downloaded twice), 0.78 MB wasted.

## How to run
python duplicate_finder.py

Then enter the folder path to scan, or press Enter to use the test folder.
## Built while learning

I am a Computer Science student learning Python, AI and automation, and building small projects in public. This was my first completed project.
