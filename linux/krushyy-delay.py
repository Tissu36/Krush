#!/usr/bin/env python3
"""KRUSHYY DELAY Linux: read-only gamepad diagnostics. Does not write firmware/settings."""
import argparse, glob, os, sys, time, statistics, select

BANNER = r"""
 _  __RUSHYY DELAY
 Linux Controller Diagnostics
"""

def devices():
    try:
        from evdev import InputDevice, list_devices
    except ImportError:
        print("Missing dependency. Install with: sudo apt install python3-evdev")
        sys.exit(2)
    found=[]
    for path in list_devices():
        try:
            d=InputDevice(path)
            caps=d.capabilities()
            if 3 in caps or 1 in caps:
                found.append(d)
        except (OSError, PermissionError):
            pass
    return found

def main():
    ap=argparse.ArgumentParser(description="Read-only PS5/DualSense and Linux gamepad diagnostics")
    ap.add_argument("--watch",action="store_true",help="watch live button/axis events")
    ap.add_argument("--sample",type=int,default=15,help="diagnostic duration in seconds (default 15)")
    args=ap.parse_args()
    print(BANNER)
    ds=devices()
    if not ds:
        print("No readable input devices found.")
        print("Connect controller by USB, unlock it, then try again.")
        print("If permission is denied, log out/in after: sudo usermod -aG input $USER")
        return
    print("Detected input devices:")
    for i,d in enumerate(ds): print(f" [{i}] {d.name} — {d.path}")
    chosen=0
    if len(ds)>1:
        try: chosen=int(input("Select device number: "))
        except ValueError: return
    if chosen<0 or chosen>=len(ds): print("Invalid selection."); return
    d=ds[chosen]
    print(f"\nSelected: {d.name}")
    print("Mode: READ ONLY — no firmware, calibration or PS5 settings are changed.")
    print("Tip: close games that may be using exclusive input, then test again.")
    if args.watch:
        print("\nLive events (Ctrl+C to stop):")
        try:
            for e in d.read_loop():
                if e.type in (1,3):
                    print(f"{time.monotonic_ns()} ns  type={e.type} code={e.code} value={e.value}")
        except PermissionError:
            print("Permission denied. Add your user to the input group and sign in again.")
        except KeyboardInterrupt: print("\nStopped.")
        return
    print(f"\nSampling input activity for {max(1,args.sample)} seconds.")
    print("Move both sticks, press buttons and squeeze triggers; release all controls for the final few seconds.")
    stamps=[]; counts={}; last_axis={}; started=time.monotonic()
    try:
        while time.monotonic()-started < max(1,args.sample):
            ready,_,_=select.select([d.fd],[],[],0.2)
            if not ready:
                continue
            for e in d.read():
                if e.type in (1,3):
                    counts[e.type]=counts.get(e.type,0)+1
                    stamps.append(time.monotonic_ns())
                    if e.type==3: last_axis[e.code]=e.value
    except KeyboardInterrupt: pass
    except PermissionError:
        print("Permission denied. See input-group instructions above."); return
    elapsed=max(.001,time.monotonic()-started)
    print("\nDIAGNOSTIC SUMMARY")
    print(f"Input events: {len(stamps)} over {elapsed:.1f}s ({len(stamps)/elapsed:.1f} events/s)")
    if len(stamps)>1:
        gaps=[(b-a)/1e6 for a,b in zip(stamps,stamps[1:])]
        print(f"Event interval median: {statistics.median(gaps):.3f} ms")
        print(f"Event interval 95th percentile: {sorted(gaps)[int(.95*(len(gaps)-1))]:.3f} ms")
    print("Last reported axis values:", last_axis or "No axis events received")
    print("\nINTERPRETATION")
    print("• Event intervals describe Linux input events, NOT end-to-end game latency.")
    print("• A centre value away from zero may indicate drift; confirm with the controller released.")
    print("• Deadzones in a game/profile can mask small drift but do not repair worn hardware.")
    print("• Compare USB and Bluetooth under the same conditions; results depend on host and driver.")
    print("• This tool cannot change PS5 firmware, controller firmware, stick hardware or console settings.")
    print("\nPS5 actions: use Settings → Accessories for supported controller options and official updates.")
    print("For DualSense Edge, configure stick/trigger deadzones in its Custom Profiles menu.")

if __name__=="__main__": main()
