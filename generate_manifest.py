import json
import os
import sys

version, out_path, root, archive_path = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]

count = 0
uncompressed_size = 0
for dirpath, _dirnames, filenames in os.walk(root):
    for name in filenames:
        full = os.path.join(dirpath, name)
        if os.path.islink(full):
            continue
        count += 1
        uncompressed_size += os.path.getsize(full)

manifest = {
    "version": version,
    "fileCount": count,
    "downloadSize": os.path.getsize(archive_path),
    "uncompressedSize": uncompressed_size,
}

with open(out_path, "w", encoding="utf-8") as out:
    json.dump(manifest, out)

print(
    f"{out_path}: {count} files, "
    f"{manifest['downloadSize']} download, "
    f"{uncompressed_size} uncompressed for version {version}"
)
