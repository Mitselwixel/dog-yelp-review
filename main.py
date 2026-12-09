import os

# One-line Yelp review, written to the grader output file.
TEXT = (
    "★☆☆☆☆ Bath Time: promised a walk, got locked in the indoor rain "
    "and robbed of my finest smell. I shook it all back onto her shoes. "
    "Balance restored."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(TEXT)


if __name__ == "__main__":
    main()
