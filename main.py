"""One-line excuse from a toaster that read its own replacement note."""

from pathlib import Path

entry = "Since March I've read 'replace toaster' on your fridge through 312 perfect slices; today the smoke alarm is saying it, and you're on a chair hushing us both."
assert len(entry) <= 160
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
