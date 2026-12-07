import sys
from typing import IO


def show(content: str) -> None:
    print("---")
    if content and not content.endswith("\n"):
        content += "\n"
    print(content, end="")
    print("---")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    name = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{name}'")
    try:
        fd: IO[str] = open(name, "r", encoding="utf-8")
    except OSError as error:
        print(f"Error opening file '{name}': {error}")
        return
    try:
        content = fd.read()
    except (OSError, UnicodeDecodeError) as error:
        print(f"Error reading file '{name}': {error}")
        return
    finally:
        fd.close()
    show(content)
    print(f"File '{name}' closed.")


if __name__ == "__main__":
    main()
