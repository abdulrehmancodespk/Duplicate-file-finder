import hashlib
import sys
from pathlib import Path

folder_input = input("Enter folder to scan (press Enter for test_files): ")
if folder_input.strip() == "":
    folder_input = "test_files"

folder = Path(folder_input)

if not folder.exists():
    print(f"Error: folder '{folder}' does not exist. Please check the name and try again.")
    sys.exit(1)

if not folder.is_dir():
    print(f"Error: '{folder}' is not a folder. Please enter a folder path.")
    sys.exit(1)

hash_groups = {}
hash_sizes = {}
files_scanned = 0

for file in folder.iterdir():
    if file.is_file():
        files_scanned += 1
        size = file.stat().st_size
        data = file.read_bytes()
        file_hash = hashlib.sha256(data).hexdigest()

        if file_hash in hash_groups:
            hash_groups[file_hash].append(file.name)
        else:
            hash_groups[file_hash] = [file.name]
            hash_sizes[file_hash] = size

duplicate_groups = [
    (file_hash, names)
    for file_hash, names in hash_groups.items()
    if len(names) >= 2
]

wasted_bytes = 0
for file_hash, names in duplicate_groups:
    extra_copies = len(names) - 1
    wasted_bytes += extra_copies * hash_sizes[file_hash]

print("Duplicate File Finder - Report")
print(f"Files scanned: {files_scanned}")
print(f"Duplicate groups found: {len(duplicate_groups)}")
print()

for number, (file_hash, names) in enumerate(duplicate_groups, start=1):
    print(f"Group {number}: {', '.join(names)}")

print()
print(f"Total wasted space: {wasted_bytes} bytes ({wasted_bytes / 1024:.2f} KB, {wasted_bytes / (1024 * 1024):.2f} MB)")
