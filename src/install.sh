#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
cd "$SCRIPT_DIR"

if ! command -v python3 &>/dev/null; then
    exit 1
fi

if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    .venv/bin/pip install --quiet -r requirements.txt
fi

if [ ! -f /usr/local/bin/learnlinuxshell ]; then
    sudo ln -s "$SCRIPT_DIR/install.sh" /usr/local/bin/learnlinuxshell
fi

.venv/bin/python main.py
