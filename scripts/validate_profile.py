"""Validate local profile assets using only the Python standard library."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text()
refs = re.findall(r'(?:src|srcset|href)="([^"]+)"', readme)
for ref in refs:
    if ref.startswith("./"):
        target = (root / unquote(urlsplit(ref).path)).resolve()
        assert target.is_relative_to(root), f"Path outside repository: {ref}"
        assert target.is_file(), f"Missing local asset: {ref}"
for name in ["dark", "light"]:
    ET.parse(root / f"assets/profile-header-{name}.svg")
assert "\u2014" not in readme, "Unexpected em dash"
assert "<script" not in readme.lower(), "GitHub profiles cannot run scripts"
print("PASS: local references, theme SVGs and profile content checks")
