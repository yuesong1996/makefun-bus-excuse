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
