def secure_archive(file_name: str, mode: str = "r",
                   content: str = "") -> tuple[bool, str]:
    try:
        if mode == "r":
            with open(file_name, "r", encoding="utf-8") as fd:
                return (True, fd.read())
        if mode == "w":
            with open(file_name, "w", encoding="utf-8") as fd:
                fd.write(content)
            return (True, "Content successfully written to file")
        return (False, f"Invalid mode '{mode}': use 'r' or 'w'")
    except (OSError, UnicodeDecodeError) as error:
        return (False, str(error))


def demo(title: str, result: tuple[bool, str]) -> None:
    print(f"Using 'secure_archive' to {title}:")
    print(result)


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    demo("read from a nonexistent file",
         secure_archive("/not/existing/file"))
    demo("read from an inaccessible file", secure_archive("/etc/shadow"))
    ok, text = secure_archive(__file__)
    demo("read from a regular file", (ok, text))
    demo("write previous content to a new file",
         secure_archive("/tmp/vault_copy.txt", "w", text))
