#!/usr/bin/env bash
set -euo pipefail
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required. Install it with your Linux package manager."; exit 1
fi
if command -v apt-get >/dev/null 2>&1; then
  echo "Installing the evdev package (you may be asked for your password)..."
  sudo apt-get update
  sudo apt-get install -y python3-evdev
else
  echo "Install the Python evdev package using your distribution's package manager, then run:"
  echo "  python3 krushyy-delay.py"
  exit 1
fi
echo
echo "Optional: allow your account to read input devices:"
echo "  sudo usermod -aG input $USER"
echo "Then sign out and back in."
echo
echo "Run: python3 krushyy-delay.py"
