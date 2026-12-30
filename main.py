"""Write the bus's one-sentence excuse to /output/entry.txt.

The sentence is spoken by the bus itself: it saw the rider waving, but
its timetable said "express" and it was too committed to the schedule
to brake, so it panicked and kept rolling.
"""

import os

SENTENCE = (
    "I saw you waving at the stop, but my timetable said 'express' and my "
    "brakes were having a very committed relationship with the schedule, "
    "so I panicked and kept rolling."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
