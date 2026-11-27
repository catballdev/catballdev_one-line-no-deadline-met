#!/usr/bin/env python3
"""Copy line.txt contents to entry.txt in the output directory.

Reads the single-line joke from line.txt and writes it to entry.txt
inside the directory specified by MAKEFUN_OUTPUT_DIR (default: /output).
Every written file gets mode 0644 (world-readable). Behaviour is
deterministic: the same input always produces the same output bytes.
"""

import os
from pathlib import Path

# Get output directory from environment variable, default to /output
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Create output directory if it does not yet exist
os.makedirs(output_dir, exist_ok=True)

# Read the exact bytes from line.txt in the same directory as this script
script_dir = Path(__file__).resolve().parent
line_path = script_dir / "line.txt"
with open(line_path, "rb") as f:
    content = f.read()

# Write the content to entry.txt in the output directory
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "wb") as f:
    f.write(content)

# Set permissions so everyone can read the file
os.chmod(output_path, 0o644)