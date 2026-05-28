"""Module to recover ancient text from a storage vault."""

import sys


def recover_ancient_text() -> None:
    """Reads and displays the contents of a file passed as an argument."""
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    filename = sys.argv[1]

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    try:
        vault_file = open(filename, "r")
        content = vault_file.read()

        print("---")
        print(content, end="")

        if content and not content.endswith("\n"):
            print()

        print("---")

        vault_file.close()
        print(f"File '{filename}' closed.")

    except FileNotFoundError:
        print(f"Error opening file '{filename}': [Errno 2] "
              f"No such file or directory: '{filename}'")
    except PermissionError:
        print(f"Error opening file '{filename}': [Errno 13] "
              f"Permission denied: '{filename}'")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")


if __name__ == "__main__":
    recover_ancient_text()
