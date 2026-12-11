"""Publish only browser assets. Never package databases, attachments or local credentials."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent.parent
dest = root / "dist"
if dest.exists():
    shutil.rmtree(dest)
dest.mkdir(parents=True, exist_ok=True)

shutil.copy2(root / "index.html", dest / "index.html")
if (root / "assets").exists():
    shutil.copytree(root / "assets", dest / "assets")
if (root / "config").exists():
    shutil.copytree(root / "config", dest / "config")
(dest / ".nojekyll").write_text("", encoding="utf-8")

print("Static files written to dist/.")
