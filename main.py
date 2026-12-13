"""Boss Never Send - make.fun entry."""
import os

ENTRY = (
    "You pinged 'quick question?' at 11:47pm, renamed final_v9_REAL to "
    "final_v10_USE_THIS by midnight, then promoted your nephew — "
    "I emotionally clocked out in March."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
