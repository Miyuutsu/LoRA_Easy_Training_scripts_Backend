#!/usr/bin/env bash
set -euo pipefail

VENV="sd_scripts/venv"

# 1. Create Python 3.13 venv if missing
if [ ! -d "$VENV" ]; then
    uv venv --python 3.13 --seed "$VENV"
fi

# 2. Install PyTorch (CUDA 12.8) — native SDPA handles FlashAttention-2 on Ada/4080
uv pip install --python "$VENV" --upgrade \
    torch torchvision \
    --index-url https://download.pytorch.org/whl/cu132

# 3. Install sd_scripts, Backend custom_scheduler (CAME/REX), and Backend deps
(cd sd_scripts && uv pip install --python venv -r requirements.txt)
uv pip install --python "$VENV" -e custom_scheduler/.
uv pip install --python "$VENV" -r requirements.txt

# 4. Write local-only config.json if it doesn't exist
if [ ! -f config.json ]; then
    cat <<'EOF' > config.json
{
  "remote": false,
  "remote_mode": "none",
  "ngrok_token": "",
  "port": 8000
}
EOF
fi
