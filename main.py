# The coffee machine has filed its excuse.
from pathlib import Path

LINE = "I am not slow; I am letting Monday finish loading before I hand you the courage to face it."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
