#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 verify.py
python3 verify2.py
echo "run.sh PASS"
