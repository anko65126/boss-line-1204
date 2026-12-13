import os

LINE = (
    "Per my last email, your 'quick question' at 6:04 p.m. Friday took "
    "four people, two spreadsheets, and the whole weekend you keep calling "
    "a team-building exercise. It was a hostage note."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
