"""Rebuild index.html (roadmap view) and list.html (plain list) from data/.

Usage:  python scripts/build.py
Edit data/sections.json (topics + "you should know") or data/articles/*.json (links), then run this.
"""
import os, runpy

HERE = os.path.dirname(os.path.abspath(__file__))
for name in ("build_map.py", "build_list.py"):
    runpy.run_path(os.path.join(HERE, name), run_name="__main__")
