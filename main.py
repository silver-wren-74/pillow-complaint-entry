import os

LINE = "You flipped me 14 times for the cold side, drooled on both, punched me flat at 3:12 a.m. — tonight I sleep on you."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
