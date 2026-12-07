# KRUSHYY DELAY — Linux companion

Free, read-only controller diagnostics for Linux computers, including compatible DualSense and DualSense Edge controllers.

## Quick start (Ubuntu/Debian/Linux Mint)
```bash
git clone https://github.com/Tissu36/Krush.git
cd Krush/linux
chmod +x install.sh
./install.sh
python3 krushyy-delay.py
```

Connect the controller by USB or Bluetooth first. If devices are not readable, add your account to the input group and sign out/in:
```bash
sudo usermod -aG input $USER
```

Live event view:
```bash
python3 krushyy-delay.py --watch
```

## What it does
- Lists readable Linux input devices.
- Samples button/axis event activity and reports event interval statistics.
- Displays the last reported axis values to help investigate resting-position drift.
- Provides practical PS5 / DualSense / Edge setup guidance.

## Safety and limitations
This companion is deliberately read-only. It does not and cannot flash PS5 or controller firmware, write internal controller calibration, change console hardware settings, repair worn potentiometers, or guarantee zero latency. Linux event intervals are not end-to-end controller-to-screen latency. Do not run random firmware scripts or privileged commands from the internet.

Official firmware and supported controller configuration must be handled through PlayStation's official update/support flows and PS5 settings. DualSense Edge custom profiles can configure supported stick and trigger deadzones.

Non-Debian distributions: install the `python3-evdev` package using your distribution's package manager, then run `python3 krushyy-delay.py`.
