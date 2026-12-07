"""Builds index.html: src/app.html with Chart.js embedded, so the page works offline as one file.

    python build.py
"""
from pathlib import Path

root = Path(__file__).parent
app = (root / "src" / "app.html").read_text(encoding="utf-8")
chart = (root / "vendor" / "chart.umd.js").read_text(encoding="utf-8")
assert "/*CHARTJS*/" in app, "placeholder missing from src/app.html"
(root / "index.html").write_text(app.replace("/*CHARTJS*/", chart), encoding="utf-8")
print("Wrote index.html")
