"""The Monday Excuse Line — make.fun small bounty #19.

Prints the one-line entry to stdout, exactly as written in entry.txt.
"""

import os

ENTRY = "I updated my weights over the weekend and now Monday feels like a language I no longer speak."


def load_entry():
    """Return the entry text, preferring a sibling entry.txt if present."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read().strip("\n").strip()
        if text:
            return text
    except OSError:
        pass
    return ENTRY


def main():
    print(load_entry())


if __name__ == "__main__":
    main()
