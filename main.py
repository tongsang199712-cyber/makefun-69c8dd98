"""Write the passive-aggressive coffee note to entry.txt."""
import os

LINE = (
    "Thanks so much for leaving two drops, just enough to remind us what coffee was; "
    "next time, please finish the pot or start a new one — we're rooting for you."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
