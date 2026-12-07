"""Builds docs/index.html (served by GitHub Pages) and docs/TrailCam-Insights.html (download copy): src/app.html with Chart.js embedded, so the page works offline as one file.

    python build.py
"""
from pathlib import Path

root = Path(__file__).parent
app = (root / "src" / "app.html").read_text(encoding="utf-8")
chart = (root / "vendor" / "chart.umd.js").read_text(encoding="utf-8")
assert "/*CHARTJS*/" in app, "placeholder missing from src/app.html"
page = app.replace("/*CHARTJS*/", chart)
# index.html = what GitHub Pages serves; TrailCam-Insights.html = the same page, named for downloading
for name in ("index.html", "TrailCam-Insights.html"):
    (root / "docs" / name).write_text(page, encoding="utf-8")
print("Wrote docs/index.html and docs/TrailCam-Insights.html")
