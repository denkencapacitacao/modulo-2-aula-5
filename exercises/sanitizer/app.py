import json
import time
from pathlib import Path

PROCESSED = Path("/data/processed")
SAFE = Path("/data/safe")
seen = set()

BLOCKED_KEYS = {"command", "shell", "exec", "payload_b64"}

PROCESSED.mkdir(parents=True, exist_ok=True)
SAFE.mkdir(parents=True, exist_ok=True)

def sanitize(obj):
    if isinstance(obj, dict):
        return {
            key: sanitize(value)
            for key, value in obj.items()
            if key not in BLOCKED_KEYS
        }
    if isinstance(obj, list):
        return [sanitize(item) for item in obj]
    return obj

print("[sanitizer] waiting for processed files")

while True:
    for source in sorted(PROCESSED.glob("*.json")):
        if source.name in seen:
            continue
        try:
            with source.open("r", encoding="utf-8") as file:
                payload = json.load(file)
            safe_payload = sanitize(payload)
            safe_payload["sanitized"] = True
            with (SAFE / source.name).open("w", encoding="utf-8") as file:
                json.dump(safe_payload, file, indent=2)
            seen.add(source.name)
            print(f"[sanitizer] sanitized {source.name}")
        except Exception as exc:
            print(f"[sanitizer] failed {source.name}: {exc}")
    time.sleep(2)
