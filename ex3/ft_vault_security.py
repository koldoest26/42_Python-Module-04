"""Module to demonstrate secure file operations using context managers."""


def secure_archive(
    filename: str,
    mode: str = "read",
    content: str = ""
) -> tuple[bool, str]:
    """Provides safe access to any file for reading or writing.

    Returns a tuple (success, message) where success is True if the
    operation succeeded, and message is the file content or error string.
    """
    try:
        if mode == "read":
            with open(filename, "r") as vault:
                return (True, vault.read())
        else:
            with open(filename, "w") as vault:
                vault.write(content)
                return (True, "Content successfully written to file")
    except OSError as e:
        return (False, f"[Errno {e.errno}] {e.strerror}: '{e.filename}'")


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"), "\n")

    print("Using 'secure_archive' to read from an inaccessible file:")
    result = secure_archive("/etc/shadow")
    # secure archive -> encrypted passwords
    print(result, "\n")
    print("Using 'secure_archive' to read from a regular file:")
    result = secure_archive("ancient_fragment.txt")
    print(result, "\n")

    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("recovered_fragment.txt", "write", result[1]))
