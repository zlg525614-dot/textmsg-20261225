# Unsent text, one sentence, written to the gate file.
import os

ENTRY = (
    "I didn't ignore you on purpose; I just replied in my head four days ago, "
    "convinced myself that counted, and moved on with my life."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
# gate: UTF-8 text, one sentence, under 200 characters
