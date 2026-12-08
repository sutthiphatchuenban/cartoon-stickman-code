# -*- coding: utf-8 -*-
r"""Create a new film project (works from ANY current folder).

    & "C:\Users\gta12\.agents\skills\cartoon-stickman-code\.venv\Scripts\python.exe" `
      "C:\Users\gta12\.agents\skills\cartoon-stickman-code\new_project.py" "E:\films\my_story" --title my_story --seconds 180
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stickman.new import main

if __name__ == "__main__":
    main()
