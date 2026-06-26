#!/bin/bash
set -e

python -c "import torchcodec" 2>/dev/null || pip install torchcodec

DEMUCS_PATH=$(python -c "import demucs; import os; print(os.path.dirname(demucs.__file__))")

pyinstaller \
  --onedir \
  --name demucs-split \
  --add-data "$DEMUCS_PATH:demucs" \
  --collect-all numpy \
  --collect-all torch \
  --collect-all torchcodec \
  -y \
  demucs_split.py
