import json
import time
from pathlib import Path

STAGING = Path("/data/staging")
PROCESSED = Path("/data/processed")
seen = set()

STAGING.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

print("[processor] waiting for staged files")

while True:
    for source in sorted(STAGING.glob("*.json")):
        if source.name in seen:
            continue
        try:
            with source.open("r", encoding="utf-8") as file:
                payload = json.load(file)
            payload["processed"] = True
            payload["risk_score"] = len(json.dumps(payload)) % 10
            with (PROCESSED / source.name).open("w", encoding="utf-8") as file:
                json.dump(payload, file, indent=2)
            seen.add(source.name)
            print(f"[processor] processed {source.name}")
        except Exception as exc:
            print(f"[processor] failed {source.name}: {exc}")
    time.sleep(2)
