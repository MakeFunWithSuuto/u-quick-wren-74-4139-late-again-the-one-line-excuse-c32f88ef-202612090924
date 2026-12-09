import os

EXCUSE = "Sorry I'm late: I got into the wrong Camry, vented about my boss for six blocks, and only then did the driver admit he wasn't my Uber."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE)
