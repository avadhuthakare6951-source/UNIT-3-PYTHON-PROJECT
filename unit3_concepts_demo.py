"""Standalone demonstration of Python Unit 3 concepts."""
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
sample_path = os.path.join(current_dir, "demo_temp.log")
print(f"1. Path Demo -> Target Path: {sample_path} | Exists: {os.path.exists(sample_path)}")

sample_entries = [
    "2026-11-30 10:00:00 INFO Service booted\n",
    "2026-11-30 10:05:12 ERROR Redis cache timeout\n",
    "2026-11-30 10:12:45 CRITICAL Disk I/O failure on /dev/sda1\n",
]
with open(sample_path, "w", encoding="utf-8") as f:
    f.writelines(sample_entries)
with open(sample_path, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]
print(f"2. File I/O Demo -> Read {len(lines)} lines safely using context manager.")

critical_only = list(filter(lambda row: "ERROR" in row or "CRITICAL" in row, lines))
print(f"3. Lambda Filter Demo -> Filtered {len(critical_only)} high-severity entries.")
timestamps = [" ".join(row.split(" ", 2)[:2]) for row in critical_only]
print(f"4. Built-ins Demo -> Earliest: {min(timestamps)} | Latest: {max(timestamps)}")
try:
    with open(os.path.join(current_dir, "non_existent_audit.log"), "r", encoding="utf-8") as f:
        _ = f.read()
except FileNotFoundError as exc:
    print(f"5. Exception Demo -> Caught expected error cleanly: {exc.strerror}")
finally:
    if os.path.exists(sample_path):
        os.remove(sample_path)
