#!/usr/bin/env python3
"""Run this file (Run button in VS Code, or `python run.py`) to open Overlap in your browser.
Press Ctrl+C in the terminal to stop it."""
import http.server, socketserver, webbrowser, os, threading

os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

with socketserver.TCPServer(("127.0.0.1", 0), Handler) as srv:   # port 0 = any free port
    url = f"http://127.0.0.1:{srv.server_address[1]}/index.html"
    print(f"Overlap running at {url}\nPress Ctrl+C to stop.")
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
