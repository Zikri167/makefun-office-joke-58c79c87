import os

SETUP = "Our wellness room takes reservations, and someone has the crying slot booked"
PUNCHLINE = "as a recurring meeting."
ENTRY_TEXT = f"{SETUP} {PUNCHLINE}"


def write_entry():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
