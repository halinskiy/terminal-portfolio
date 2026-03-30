#!/usr/bin/env bash
set -e

PKG="halinskiy-portfolio"
MODULE="portfolio"

# ── find python ───────────────────────────────────────────────
PY=""
for cmd in python3 python; do
    if command -v "$cmd" &>/dev/null; then
        PY="$cmd"
        break
    fi
done

if [ -z "$PY" ]; then
    echo "Python 3 not found. Install it first:"
    echo "  brew install python3"
    exit 1
fi

echo "Using $($PY --version) at $(which $PY)"

# ── upgrade pip quietly ───────────────────────────────────────
echo "Preparing environment..."
$PY -m pip install --user --upgrade --quiet pip 2>/dev/null \
    || $PY -m pip install --user --upgrade --quiet --break-system-packages pip 2>/dev/null \
    || true

# ── install package ───────────────────────────────────────────
echo "Installing $PKG..."
$PY -m pip install --user --quiet "$PKG" 2>/dev/null \
    || $PY -m pip install --user --quiet --break-system-packages "$PKG" 2>/dev/null \
    || { echo "pip install failed. Try: brew install python3 && pip3 install $PKG"; exit 1; }

# ── run ───────────────────────────────────────────────────────
echo "Launching portfolio..."
exec $PY -m $MODULE
