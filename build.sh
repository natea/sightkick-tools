#!/bin/bash
set -e

DEMUCS_PATH=$(python -c "import demucs; import os; print(os.path.dirname(demucs.__file__))")

pyinstaller \
  --onedir \
  --name demucs-split \
  --add-data "$DEMUCS_PATH:demucs" \
  --collect-all numpy \
  -y \
  demucs_split.py
