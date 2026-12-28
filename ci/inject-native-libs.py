#!/usr/bin/env python3
"""Add stored arm64 JNI libraries omitted when the Android strip task is skipped."""
import sys
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED

apk = Path(sys.argv[1])
overlay = Path(sys.argv[2])
with ZipFile(apk, "a", compression=ZIP_STORED) as z:
    existing = set(z.namelist())
    for library in sorted(overlay.rglob("*.so")):
        entry = "lib/arm64-v8a/" + library.name
        if entry in existing:
            continue
        z.write(library, arcname=entry, compress_type=ZIP_STORED)
