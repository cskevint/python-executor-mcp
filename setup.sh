#!/usr/bin/env bash
# setup.sh — One-time setup for python-executor-mcp
# Run this once after cloning the repo.

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV="$SCRIPT_DIR/.venv"
PYTHON="$VENV/bin/python"

echo ""
echo "=== python-executor-mcp setup ==="
echo ""

# 1. Create venv
echo "[1/3] Creating virtual environment at .venv ..."
python3 -m venv "$VENV"

# 2. Install dependencies
echo "[2/3] Installing dependencies (mcp, fastmcp) ..."
"$VENV/bin/pip" install --upgrade pip -q
"$VENV/bin/pip" install -r "$SCRIPT_DIR/requirements.txt" -q

# 3. Print config block for each tool
echo "[3/3] Done! Here is your config block (with absolute paths):"
echo ""
echo "---------------------------------------------------------------"
echo "  Python executable : $PYTHON"
echo "  Server script     : $SCRIPT_DIR/server.py"
echo "---------------------------------------------------------------"
echo ""
echo "Use these values when registering the server in your tools."
echo "See README.md for per-tool instructions."
echo ""

# 4. Optionally register with Claude Code if it's installed
if command -v claude &> /dev/null; then
    echo "Detected Claude Code — registering at user scope automatically..."
    claude mcp add python-executor --scope user -- "$PYTHON" "$SCRIPT_DIR/server.py"
    echo "  ✓ Registered. Verify with: claude mcp list"
else
    echo "Claude Code not found in PATH — register manually per README.md."
fi

echo ""
echo "Setup complete."
