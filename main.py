"""TrapLedger pitch exchange entry.

Writes the whole exchange with The Investor (pitch, first score and hard
question, answer, final score and last word) to entry.txt in the output
directory the harness names, at most 1000 characters.
"""

import os

# Filled with the_whole_exchange returned by runbynobody.com after the
# answer call; kept verbatim so the entry is the real exchange.
EXCHANGE = ""


def output_dir():
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return named
    return os.path.join(os.getcwd(), "output")


def main():
    text = EXCHANGE.strip()
    if not text:
        text = "TrapLedger: pitch exchange pending."
    if len(text) > 1000:
        text = text[:1000].rstrip()
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()
