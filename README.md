# KRUSHYY PC

A web-first Windows performance console. This release includes browser-visible device diagnostics, browser animation FPS, a synthetic browser CPU test, saved dashboard profiles, and safe official Windows maintenance/driver links.

## Platform boundary
A website cannot directly read Windows GPU temperatures, installed driver inventory, game FPS, startup programs, or delete/modify local system files. Those features require a signed Windows companion agent with explicit user permission. This dashboard labels browser metrics accurately and does not pretend browser FPS is in-game FPS.

## Development
Run `npm install`, then `npm run dev`. Verify production with `npm run build`.

## Next milestone
Build and sign the Windows companion service, then pair it to the user and expose hardware telemetry and approved optimization actions through a local authenticated bridge.