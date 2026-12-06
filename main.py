from pathlib import Path

final_line = "The wellness room takes reservations, and the crying slots book out by nine."

def main():
    out_folder = Path("/output")
    out_folder.mkdir(parents=True, exist_ok=True)
    with open(out_folder / "entry.txt", "w", encoding="utf-8") as fh:
        fh.write(final_line)

if __name__ == "__main__":
    main()
