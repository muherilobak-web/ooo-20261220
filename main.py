import os

LINE = "I'm out until Friday; your email is being held unharmed in my inbox and will be released in exchange for one (1) cancelled recurring meeting."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
