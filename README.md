# KRUSHYY DELAY

A free, browser-based PS5 controller companion. Designed for Chromebooks, Windows PCs, Macs, Linux computers and other modern browsers—no Windows application required.

## Features

- Browser Gamepad API DualSense / DualSense Edge button tester.
- Live stick position display and adjustable resting-position threshold check.
- Trigger pressure values where exposed by the browser and controller.
- PS5 60Hz and 120Hz display setup guides.
- Fortnite controller and connection checklist.
- Responsive mobile, Chromebook and desktop layout.

## Important limitations

- Controller testing depends on browser Gamepad API support and the device's USB/Bluetooth connection. Connect the controller and press a button to activate it.
- Browser polling is not a true end-to-end controller-to-screen latency measurement.
- The stick check reports browser-observed resting position; it cannot calibrate controller firmware or prove a physical defect.
- This website cannot remotely change PS5 settings, controller firmware, game settings, or hardware.
- A 120Hz display does not guarantee a game will render at 120 FPS. PS5 supports up to 120Hz output, not 144Hz output.

## Development

```bash
npm install
npm run dev
npm run build
```

Deploy as a standard Next.js application on Vercel or another Next.js host. Serve over HTTPS for best browser API compatibility.
