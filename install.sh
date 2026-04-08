#!/usr/bin/env bash
set -euo pipefail

INSTALL_DIR="$HOME/.local/share/wheather"
BIN_DIR="$HOME/.local/bin"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "==> Criando venv em $INSTALL_DIR/venv..."
mkdir -p "$INSTALL_DIR"
python3 -m venv "$INSTALL_DIR/venv"
"$INSTALL_DIR/venv/bin/pip" install --quiet -r "$SCRIPT_DIR/requirements.txt"

echo "==> Copiando modulos..."
cp -r "$SCRIPT_DIR/wheather" "$INSTALL_DIR/"

echo "==> Criando symlink em $BIN_DIR/wheather..."
mkdir -p "$BIN_DIR"
ln -sf "$INSTALL_DIR/venv/bin/python" "$INSTALL_DIR/python"
cat > "$BIN_DIR/wheather" << 'WRAPPER'
#!/usr/bin/env bash
exec "$HOME/.local/share/wheather/venv/bin/python" -m wheather.wheather "$@"
WRAPPER
chmod +x "$BIN_DIR/wheather"

echo "==> Instalado! Execute: wheather"
