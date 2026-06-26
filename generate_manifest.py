import json
import os
import sys

version, out_path, root = sys.argv[1], sys.argv[2], sys.argv[3]

count = 0
for dirpath, _dirnames, filenames in os.walk(root):
    for name in filenames:
        if not os.path.islink(os.path.join(dirpath, name)):
            count += 1

manifest = {"version": version, "fileCount": count}

with open(out_path, "w", encoding="utf-8") as out:
    json.dump(manifest, out)

print(f"{out_path}: {count} files for version {version}")
