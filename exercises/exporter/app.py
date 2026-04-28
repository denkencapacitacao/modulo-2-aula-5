import json
import time
from http.server import SimpleHTTPRequestHandler
from pathlib import Path
from socketserver import TCPServer
from threading import Thread

SAFE = Path("/data/safe")
OUTPUT = Path("/data/output")
seen = set()

SAFE.mkdir(parents=True, exist_ok=True)
OUTPUT.mkdir(parents=True, exist_ok=True)

def export_loop():
    print("[exporter] exporting safe files")
    while True:
        for source in sorted(SAFE.glob("*.json")):
            if source.name in seen:
                continue
            try:
                with source.open("r", encoding="utf-8") as file:
                    payload = json.load(file)
                report = OUTPUT / f"{source.stem}.report.txt"
                with report.open("w", encoding="utf-8") as file:
                    file.write("Secure Processing Report\n")
                    file.write("========================\n")
                    file.write(json.dumps(payload, indent=2))
                    file.write("\n")
                seen.add(source.name)
                print(f"[exporter] exported {report.name}")
            except Exception as exc:
                print(f"[exporter] failed {source.name}: {exc}")
        time.sleep(2)

def http_server():
    import os
    os.chdir(OUTPUT)
    with TCPServer(("0.0.0.0", 8088), SimpleHTTPRequestHandler) as server:
        print("[exporter] serving reports on :8088")
        server.serve_forever()

Thread(target=export_loop, daemon=True).start()
http_server()
