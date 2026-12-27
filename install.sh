#!/usr/bin/env bash
set -e

if command -v pkg >/dev/null 2>&1; then
  pkg update -y && pkg install -y python git
elif command -v pacman >/dev/null 2>&1; then
  sudo pacman -Syu --noconfirm --needed python python-pip git
elif command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update && sudo apt-get install -y python3 python3-pip git
fi

python3 -m pip install --upgrade pip
pip install -e . --break-system-packages 2>/dev/null || pip install -e .
bash setup.sh
echo "[+] N0wMI 0SINT installed! Try: n0wmi info"
