#!/usr/bin/env bash
set -euo pipefail
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
if [ ! -f .env ]; then cp .env.example .env; fi
echo "Instalação concluída. Ative com: source .venv/bin/activate"
echo "Depois execute: python -m trollgianismia"
