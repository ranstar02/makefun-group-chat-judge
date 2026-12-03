"""Name the group chat between you and the judge AI.

The name is "Contempt of Chat" — a one-word twist on "contempt of
court". The judge AI holds the gavel in this chat, so the chat itself
is charged with contempt: a courtroom pun, aimed at a group chat, that
lands on the first read and sounds like a name someone would actually
set. Short, punchy, one clean line, no explanation needed.

The program writes that single name to /output/entry.txt (falling
back to ./output/entry.txt when /output is not writable), so the
make.fun judge can read it.
"""

ENTRY = "Contempt of Chat"


def validate_entry(text):
    """Check the entry is a single clean line of 1-140 characters."""
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    return text


def write_entry(text):
    """Write the entry to /output/entry.txt, or ./output/entry.txt as fallback."""
    import os

    for candidate in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(candidate) or ".", exist_ok=True)
            with open(candidate, "w", encoding="utf-8") as handle:
                handle.write(text)
            return candidate
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    """Validate the name, write it, read it back and report."""
    validate_entry(ENTRY)
    path = write_entry(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY, "round-trip mismatch"
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
