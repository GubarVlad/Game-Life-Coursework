#!/bin/bash
set -euo pipefail
test_dir="$(cd "$(dirname "$0")" && pwd)"
python3 "$test_dir/run.py"
open "$test_dir/results.html"
