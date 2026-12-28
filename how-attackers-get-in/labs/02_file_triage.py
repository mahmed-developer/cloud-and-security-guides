"""Lab 2: static triage. Learn about a file without running it.
Usage: python3 02_file_triage.py [file]   (with no file, uses a harmless sample)"""
import hashlib, math, os, re, sys
from collections import Counter

def entropy(data):
    """0 = all one byte, 8 = looks random (compressed or encrypted)."""
    n = len(data) or 1
    return -sum(c / n * math.log2(c / n) for c in Counter(data).values()) + 0.0

RULES = {   # a string is a clue, never a verdict
    "deletes shadow copies": rb"vssadmin.{0,20}delete shadows",
    "encoded PowerShell":    rb"powershell.{0,40}-enc",
    "hard-coded URL":        rb"https?://[\w./-]+",
}

def triage(name, data):
    print(f"{name}: {len(data)} bytes, starts with {data[:2]!r}")
    print("  sha256 ", hashlib.sha256(data).hexdigest()[:32] + "...")
    print(f"  entropy {entropy(data):.2f} / 8")
    for label, pattern in RULES.items():
        if hit := re.search(pattern, data, re.I):
            print("  clue   ", label, "->", hit.group().decode(errors="replace"))

if len(sys.argv) > 1:
    triage(sys.argv[1], open(sys.argv[1], "rb").read())
else:   # inert text and random bytes, nothing here can execute
    fake = (b"MZ" + b"This program cannot be run in DOS mode. " * 20 +
            b"cmd /c vssadmin delete shadows /all http://c2.example/key")
    triage("invoice.exe", fake)
    triage("notes.txt", b"Meeting moved to Tuesday at ten. Bring the budget. " * 40)
    triage("notes.txt.locked", os.urandom(2000))
