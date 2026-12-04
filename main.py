"""Write the one-line headline to /output/entry.txt."""

# One line, headline voice, the joke lands on the final word.
# Deterministic: the same text on every run, no network, no input.
import os

HEADLINE = (
    "Crypto Dies at Zero; Man Who Memorized His 24 Seed Words "
    "for Ten Years Finally Has a Party Trick"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
