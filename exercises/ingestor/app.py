import json
import shutil
import time
from pathlib import Path

INPUT = Path("/data/input")
STAGING = Path("/data/staging")
seen = set()

INPUT.mkdir(parents=True, exist_ok=True)
STAGING.mkdir(parents=True, exist_ok=True)

print("[ingestor] watching input directory")

while True:
    for source in sorted(INPUT.glob("*.json")):
        if source.name in seen:
            continue
        try:
            with source.open("r", encoding="utf-8") as file:
                json.load(file)
            target = STAGING / source.name
            shutil.copyfile(source, target)
            seen.add(source.name)
            print(f"[ingestor] accepted {source.name}")
        except Exception as exc:
            print(f"[ingestor] rejected {source.name}: {exc}")
    time.sleep(2)
