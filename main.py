import os

LINE = "Don't repot me into hope again — the last bigger pot just gave your neglect more room."


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1-160 characters on one line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        raise RuntimeError("MAKEFUN_OUTPUT_DIR must be set")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
