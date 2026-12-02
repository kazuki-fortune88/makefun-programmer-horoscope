import os
HOROSCOPE = "Mars lights up your standup today — you'll declare 'no blockers' while quietly holding the one bug that blocks everyone else."
os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True); open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8").write(HOROSCOPE + "\n")
