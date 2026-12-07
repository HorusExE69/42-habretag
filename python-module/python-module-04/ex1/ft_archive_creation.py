import sys
from typing import IO


def show(content: str) -> None:
    print("---")
    if content and not content.endswith("\n"):
        content += "\n"
    print(content, end="")
    print("---")


def read_file(name: str) -> str | None:
    try:
        fd: IO[str] = open(name, "r", encoding="utf-8")
    except OSError as error:
        print(f"Error opening file '{name}': {error}")
        return None
    try:
        return fd.read()
    except (OSError, UnicodeDecodeError) as error:
        print(f"Error reading file '{name}': {error}")
        return None
    finally:
        fd.close()


def transform(content: str) -> str:
    result = ""
    for line in content.splitlines():
        result += line + "#\n"
    return result


def save_file(name: str, content: str) -> None:
    print(f"Saving data to '{name}'")
    try:
        fd: IO[str] = open(name, "w", encoding="utf-8")
    except OSError as error:
        print(f"Error opening file '{name}': {error}")
        print("Data not saved.")
        return
    try:
        fd.write(content)
    except OSError as error:
        print(f"Error writing file '{name}': {error}")
        print("Data not saved.")
        return
    finally:
        fd.close()
    print(f"Data saved in file '{name}'.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    name = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{name}'")
    content = read_file(name)
    if content is None:
        return
    show(content)
    print(f"File '{name}' closed.")
    print("Transform data:")
    new_content = transform(content)
    show(new_content)
    try:
        new_name = input("Enter new file name (or empty): ")
    except EOFError:
        new_name = ""
        print("")
    if new_name:
        save_file(new_name, new_content)
    else:
        print("Not saving data.")


if __name__ == "__main__":
    main()
