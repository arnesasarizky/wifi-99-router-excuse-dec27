# One line, in the router's own voice, at the 99% drop.
import os

LINE = "Sorry, at 99% my firmware remembered I was a $19 router, panicked, blinked red 3 times, and rebooted before your last 42MB could judge me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
