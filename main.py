#!/usr/bin/env python3
"""Write the one-line human review for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "At the self-checkout I scanned my lunch and my nerve, and the machine said I was an unexpected item in the bagging area. ★★☆☆☆"

assert 1 <= len(TEXT) <= 280

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
print(len(TEXT), file=sys.stderr)
