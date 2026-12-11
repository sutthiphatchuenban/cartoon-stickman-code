# -*- coding: utf-8 -*-
r"""Project runner. Do not edit (except SKILL if the skill folder moved).
Usage (always with the skill's python):
    <skill>\.venv\Scripts\python.exe make.py check | staging | tts | stills | frame 12.5 | preview [720|540|1080] [S05 [S08]] | render | qa | all
"""
import os, sys
SKILL = r"__SKILL__"
sys.path.insert(0, SKILL)
from stickman import engine

if __name__ == "__main__":
    ok = engine.main(os.path.dirname(os.path.abspath(__file__)), sys.argv[1:])
    sys.exit(0 if ok in (True, None) else 1)
