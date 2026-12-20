#!/usr/bin/env bash
# Instala os adaptadores do DesignSchool num projeto.
set -euo pipefail
DESTINO="${1:-.}"
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$RAIZ/Plugin/cli/designschool.py" instalar "$DESTINO"
