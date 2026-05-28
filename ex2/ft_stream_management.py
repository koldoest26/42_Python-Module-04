"""Module to demonstrate stream management in the Cyber Archives."""

import sys


def main() -> None:
    """Reads a file, transforms its content, and saves it using streams."""
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    filename = sys.argv[1]

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    print("---\n")

    try:
        vault_file = open(filename, "r")
        content = vault_file.read()
        print(content, end="")
        vault_file.close()

        if content and not content.endswith("\n"):
            print()
        print("---")
        print(f"File '{filename}' closed.")

    except FileNotFoundError:
        print(f"[STDERR] Error opening file '{filename}': [Errno 2] "
              f"No such file or directory: '{filename}'", file=sys.stderr)
        return
    except PermissionError:
        print(f"[STDERR] Error opening file '{filename}': [Errno 13] "
              f"Permission denied: '{filename}'", file=sys.stderr)
        return
    except OSError as e:
        print(f"[STDERR] Error opening file '{filename}': {e}",
              file=sys.stderr)
        return

    print("Transform data:")
    print("---\n")
    lines = content.splitlines()
    transformed_lines = []

    for line in lines:
        transformed_line = line + "#"
        transformed_lines.append(transformed_line)
        print(transformed_line)

    # Replaced input() with sys.stdout and sys.stdin.readline
    print("\n---")
    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()  # Force the prompt to show up before waiting for input

    # Read the input from standard input stream
    new_filename = sys.stdin.readline()

    # sys.stdin.readline() captures the 'Enter' key (\n), so we remove it
    if new_filename.endswith("\n"):
        new_filename = new_filename[:-1]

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

        except FileNotFoundError:
            print(f"[STDERR] Error opening file '{new_filename}': [Errno 2] "
                  f"No such file or directory: '{new_filename}'",
                  file=sys.stderr)
            print("Data not saved.")
        except PermissionError:
            print(f"[STDERR] Error opening file '{new_filename}': [Errno 13] "
                  f"Permission denied: '{new_filename}'", file=sys.stderr)
            print("Data not saved.")
        except OSError as e:
            print(f"[STDERR] Error opening file '{new_filename}': {e}",
                  file=sys.stderr)
            print("Data not saved.")


if __name__ == "__main__":
    main()
