import json
import os
import sys

version, out_path, root = sys.argv[1], sys.argv[2], sys.argv[3]

files = []
for dirpath, _dirnames, filenames in os.walk(root):
    for name in filenames:
        full = os.path.join(dirpath, name)
        if os.path.islink(full):
            continue
        rel = os.path.relpath(full, root)
        files.append(rel.replace(os.sep, "/"))

files.sort()

manifest = {"version": version, "fileCount": len(files), "files": files}

with open(out_path, "w", encoding="utf-8") as out:
    json.dump(manifest, out)

print(f"{out_path}: {len(files)} files for version {version}")
