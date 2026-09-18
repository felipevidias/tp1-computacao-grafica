#!/usr/bin/env bash
set -euo pipefail

ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"

echo "=== PYTEST ==="
"$ROOT/.venv/bin/pytest" -q

echo
echo "=== COMPILEALL ==="
"$ROOT/.venv/bin/python" \
    -m compileall \
    -q src

echo
echo "=== GIT DIFF CHECK ==="
git diff --check

echo
echo "=== IMPORT ==="
"$ROOT/.venv/bin/python" -c \
    "import src.main; print('src.main OK')"

echo
echo "VALIDACAO OK"
