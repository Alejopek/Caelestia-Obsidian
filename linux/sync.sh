#!/bin/bash
set -eu
root=$(dirname "$(dirname "$(realpath "$0")")")
vault=$(realpath "${1:?Indica la ruta de la bóveda}")
python3 "$root/install.py" "$vault"
units="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
mkdir -p "$units"
cat > "$units/obsidian-caelestia.service" <<UNIT
[Unit]
Description=Actualizar la paleta de Obsidian desde Caelestia

[Service]
Type=oneshot
ExecStart=/usr/bin/python3 "$root/install.py" "$vault"
UNIT
cat > "$units/obsidian-caelestia.path" <<UNIT
[Unit]
Description=Seguir los cambios de esquema de Caelestia

[Path]
PathChanged=${XDG_STATE_HOME:-$HOME/.local/state}/caelestia/scheme.json

[Install]
WantedBy=default.target
UNIT
systemctl --user daemon-reload
systemctl --user enable --now obsidian-caelestia.path
systemctl --user restart obsidian-caelestia.path
