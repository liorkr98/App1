"""Embed the fonts into the dashboard prototype so it opens offline as one file.

Edit prototype.src.html, then run: python dashboard/build_prototype.py
"""
from pathlib import Path

here = Path(__file__).parent
src = (here / "prototype.src.html").read_text(encoding="utf-8")
fonts = (here / "fonts.css").read_text(encoding="utf-8")
assert src.count("/*FONTS*/") == 1, "prototype.src.html must contain /*FONTS*/ once"
(here / "prototype.html").write_text(src.replace("/*FONTS*/", fonts), encoding="utf-8")
print("wrote dashboard/prototype.html")
