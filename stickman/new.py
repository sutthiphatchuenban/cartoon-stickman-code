# -*- coding: utf-8 -*-
r"""Create a new film project folder from the template.

    <skill>\.venv\Scripts\python.exe -m stickman.new "E:\films\my_story" --title "ชื่อเรื่อง" --seconds 180
Creates: story.py (demo you will REPLACE), make.py (runner), build/ (outputs).
"""
import argparse, os, re, shutil
from .core import PKG

ROOT = os.path.abspath(os.path.join(PKG, ".."))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder"); ap.add_argument("--title", default="my_story"); ap.add_argument("--seconds", type=int, default=180)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.folder, exist_ok=True)
    for f in ("story.py", "make.py"):
        dst = os.path.join(a.folder, f)
        if os.path.exists(dst) and not a.force:
            print("exists, not overwritten:", dst); continue
        s = open(os.path.join(ROOT, "template", f), encoding="utf-8").read()
        s = s.replace("__SKILL__", ROOT)
        if f == "story.py":
            s = re.sub(r'^TITLE = .*$', f'TITLE = "{a.title}"', s, flags=re.M)
            s = re.sub(r'^TARGET = .*$', f'TARGET = {a.seconds}', s, flags=re.M)
        open(dst, "w", encoding="utf-8").write(s)
        print("wrote", dst)
    os.makedirs(os.path.join(a.folder, "build"), exist_ok=True)
    py = os.path.join(ROOT, ".venv", "Scripts", "python.exe")
    print("\nnext:\n  cd \"%s\"\n  & \"%s\" make.py check" % (a.folder, py))

if __name__ == "__main__":
    main()
