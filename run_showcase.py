#!/usr/bin/env python3
"""Start the complete offline floor-bell emulator showcase."""
from __future__ import annotations
import argparse
import http.server
import pathlib
import subprocess
import threading
import webbrowser

HERE = pathlib.Path(__file__).resolve().parent
PORT = 8765


def run_demo():
    script = HERE / "floorbell_demo.py"
    result = subprocess.run(["python3", str(script), "all"], cwd=HERE, text=True)
    if result.returncode:
        raise SystemExit(result.returncode)


def explain(port):
    print("\n=== wire2sound_distorsion showcase ===\n")
    print("This showcase is offline. It does not contact or modify a device.\n")
    print("Flow demonstrated:")
    print("  doorbell event")
    print("    -> ring_info lookup")
    print("    -> ring type / codec selection")
    print("    -> audio loader")
    print("    -> decoder and playback scheduler")
    print("    -> DSP playback command\n")
    print("Diagnosis:")
    print("  The bundled doorbell audio is identical in both firmware versions.")
    print("  The persistent ring_info table is missing.")
    print("  Missing or wrong ring metadata can select the wrong decoder during playback.")
    print("  Uploaded ringtone registration fails before it can create a valid row.\n")
    print("Browser:")
    print(f"  http://127.0.0.1:{port}/")
    print(f"  {HERE / 'index.html'}\n")
    print("Reports:")
    for name in ("demo-trace.txt", "floorbell-flow-diff.md", "codec-transition-flow.md", "doorbell-recording-analysis.md", "ring_info-flow-test.md", "ring_info-wrong-row-test.md"):
        p = HERE / name
        if p.exists(): print(f"  {p}")
    print("\nPress Ctrl-C to stop the local showcase server.\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--no-browser", action="store_true", help="do not open the browser automatically")
    ap.add_argument("--port", type=int, default=PORT)
    args = ap.parse_args()

    port = args.port
    run_demo()
    handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(*a, directory=str(HERE), **kw)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    explain(port)
    if not args.no_browser:
        webbrowser.open(f"http://127.0.0.1:{port}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping showcase.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
