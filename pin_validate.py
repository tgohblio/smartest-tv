#!/usr/bin/env python3
"""Validate stv's patched LG PIN pairing path end-to-end."""
import asyncio
import sys

from smartest_tv.drivers.lg import LGDriver


async def main() -> int:
    d = LGDriver(ip="192.168.1.18")
    print("Requesting PIN pairing — a code should appear on the TV now.", flush=True)
    remote = await d.start_pin_pairing()
    print("PIN socket open. Waiting for code...", flush=True)

    # Read PIN on a worker thread so the event loop stays alive.
    pin = await asyncio.to_thread(input, "Enter the PIN shown on the TV: ")
    pin = pin.strip()

    try:
        key = await d.finish_pin_pairing(remote, pin)
    except Exception as exc:
        print(f"PIN pairing FAILED: {type(exc).__name__}: {exc}", flush=True)
        return 1
    print(f"PIN pairing SUCCESS — client-key: {key[:12]}...", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
