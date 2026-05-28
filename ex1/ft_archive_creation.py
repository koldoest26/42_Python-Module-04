"""Module to create a new archive and write preservation data."""

import sys


def main() -> None:
    """Reads a file, transforms its content, and saves it to a new archive."""
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    filename = sys.argv[1]

    print("=== Cyber Archives Recovery & Preservation ===")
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
        return
    except PermissionError:
        print(f"Error opening file '{filename}': [Errno 13] "
              f"Permission denied: '{filename}'")
        return
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return

    print("Transform data:")
    lines = content.splitlines()
    transformed_lines = [line + "#" for line in lines]

    print("---")
    for line in transformed_lines:
        print(line)
    print("---")

    new_filename = input("Enter new file name (or empty): ")

    if not new_filename:
        print("Not saving data.")
    else:
        print(f"Saving data to '{new_filename}'")
        try:
            new_file = open(new_filename, "w")
            for line in transformed_lines:
                new_file.write(line + "\n")
            new_file.close()
            print(f"Data saved in file '{new_filename}'.")
        except OSError as e:
            print(f"Error saving file '{new_filename}': {e}")


if __name__ == "__main__":
    main()
