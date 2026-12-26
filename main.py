"""Passive-aggressive note for two drops of coffee left; writes entry.txt."""
import os

LINE = "Thanks for leaving two drops — just enough to remind the rest of us what coffee was. Next time, finish the pot or start a new one; we're all rooting for you."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(len(LINE))

if __name__ == "__main__":
    main()
