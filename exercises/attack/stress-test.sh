#!/bin/sh
echo "[attack] installing stress-ng if available"
apk add --no-cache stress-ng >/dev/null 2>&1 || true
echo "[attack] starting memory stress"
stress-ng --vm 1 --vm-bytes 512M --timeout 20s
