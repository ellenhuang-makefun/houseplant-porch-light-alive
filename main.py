import os

PARTS = [
    "You timed the porch light ",
    "to fool burglars, ",
    "closed my curtains ",
    "for your whole twelve-day holiday, ",
    "and left me in the dark, ",
    "so the house looked alive ",
    "and I didn't.",
]

ENTRY = "".join(PARTS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
