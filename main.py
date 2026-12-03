"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short text to /output/entry.txt: a day-by-day seven-day
desk-break plan for office workers. One routine per day, five minutes
or less, no equipment. Fully deterministic: fixed text, no randomness,
no time, no network, so every run produces byte-identical output.
"""

import os

ENTRY = """Seven-Day Desk-Break Plan — 5 min a day, no equipment, no mat, no excuses. Move slowly, pain-free range only; stop if anything hurts.

Daily base, every day: 20-20-20 eye rest (20 ft away, 20 sec) + 5 chin tucks (3 sec each) + 4 box breaths (in 4, hold 4, out 4, hold 4).

Mon — Neck, 10:30: slow neck half-circles, 5 each way; ear to shoulder, 15 sec each side.
Tue — Shoulders, 11:00: rolls, 10 back, 10 forward; squeeze shoulder blades, 5 sec, 8 reps.
Wed — Lower back, 14:00: seated side bends, 10 sec each side; gentle seated twist, 10 sec each side.
Thu — Wrists, 10:30: wrist circles, 10 each way; finger spreads, 5 sec, 5 reps; shake hands, 10 sec.
Fri — Eyes, 15:00: slow blinks, 10; far-near focus, 5 times; palms over closed eyes, 20 sec.
Sat — Posture, 09:30: sit tall, shoulders down; stand, reach up, 10 sec; walk to get water.
Sun — Full reset, 17:00: pick three favourite moves, 30 sec each; slow breathing, 1 min.

By Sunday you will know it by heart.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
