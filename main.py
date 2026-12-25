#!/usr/bin/env python3
"""Saltwind Vale: Lantern Road - optional local server.

The game itself is index.html and needs no server: just open it in a
browser. Run this file only if you prefer a local http address:

    python3 main.py          # serve on http://127.0.0.1:8000
    python3 main.py --help   # print how to play and exit
"""
import http.server
import socketserver
import sys
from pathlib import Path

HOW_TO_PLAY = """
Saltwind Vale: Lantern Road
---------------------------
Open index.html in any modern browser to play.
Walk with WASD / arrow keys (or the on-screen touch buttons),
talk to villagers with E / Space (or TALK), hold Shift to hurry.
Quest: recover the 7 lost lanterns from beach to mountain pass.
"""


def main() -> None:
    if "--help" in sys.argv or "-h" in sys.argv:
        print(HOW_TO_PLAY)
        return
    root = Path(__file__).resolve().parent
    handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(
        *a, directory=str(root), **kw
    )
    with socketserver.TCPServer(("127.0.0.1", 8000), handler) as server:
        print(HOW_TO_PLAY)
        print("Serving at http://127.0.0.1:8000  (Ctrl+C to stop)")
        server.serve_forever()


if __name__ == "__main__":
    main()
