#!/usr/bin/env bash
set -euo pipefail
umask 077
cd /opt/ai-freelancer-os
[[ "$(id -un)" == freelancer ]] || { echo "Run as freelancer, not root"; exit 1; }
echo "=== Server capacity ==="
free -h
nproc
df -h .
for tool in python3 git node npm docker ollama n8n; do
  if command -v "$tool" >/dev/null; then
    echo "[FOUND/SKIP] $tool: $(command -v "$tool")"
  else
    echo "[MISSING] $tool"
  fi
done
command -v python3 >/dev/null || { echo "Administrator must provision Python 3 separately"; exit 1; }
available=$(awk '/MemAvailable:/ {print $2}' /proc/meminfo)
disk=$(df -Pk . | awk 'NR==2 {print $4}')
(( available >= 1048576 && disk >= 1048576 )) || { echo "Insufficient spare resources; stopping"; exit 1; }
mkdir -p private logs
test -f private/leads.csv || printf 'url\n' > private/leads.csv
python3 -m py_compile local_agent.py
if [[ -x .venv/bin/python ]]; then
  echo "[SKIP] Existing virtual environment"
else
  python3 -m venv .venv || { echo "Python venv support missing; ask administrator to provision it"; exit 1; }
fi
if [[ "${INSTALL_BROWSER:-0}" == 1 ]]; then
  (( available >= 4194304 && disk >= 5242880 )) || { echo "Browser installation requires more spare resources"; exit 1; }
  if .venv/bin/python -c 'import playwright' 2>/dev/null; then
    echo "[SKIP] Playwright already installed in project environment"
  else
    .venv/bin/python -m pip install 'playwright==1.51.0'
  fi
  export PLAYWRIGHT_BROWSERS_PATH="$PWD/private/browsers"
  if .venv/bin/python -c 'from playwright.sync_api import sync_playwright; from pathlib import Path; p=sync_playwright().start(); assert Path(p.chromium.executable_path).is_file(); p.stop()' 2>/dev/null; then
    echo "[SKIP] Project Chromium already installed"
  else
    .venv/bin/python -m playwright install chromium
  fi
fi
echo "Core setup complete. Optional browser installed only if requested."
echo "Ollama, n8n and external credentials require separate capacity/authentication review."
echo "No services started, no deployment, no paid API calls."
