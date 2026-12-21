
import argparse
from pathlib import Path


def clean_text(text, remove_empty=False):
    """Clean extra whitespace from text."""
    lines = [line.strip() for line in text.splitlines()]

    if remove_empty:
        lines = [line for line in lines if line]

    return "\n".join(lines) + ("\n" if lines else "")


def main():
    parser = argparse.ArgumentParser(
        description="A simple Python text cleaning tool."
    )
    parser.add_argument("input", help="Input text file")
    parser.add_argument(
        "-o", "--output",
        default="cleaned.txt",
        help="Output file (default: cleaned.txt)"
    )
    parser.add_argument(
        "--remove-empty",
        action="store_true",
        help="Remove empty lines"
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.is_file():
        parser.error(f"Input file not found: {input_path}")

    if input_path.resolve() == output_path.resolve():
        parser.error("Input and output files must be different.")

    try:
        original = input_path.read_text(encoding="utf-8")
        cleaned = clean_text(original, args.remove_empty)
        output_path.write_text(cleaned, encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))

    print(f"Text cleaned successfully: {output_path}")


if __name__ == "__main__":
    main()
