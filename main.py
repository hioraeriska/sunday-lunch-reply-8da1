"""Write the one-line late-reply excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry, I read your text to my mum for advice, "
    "she replied 'yes, love' as me, "
    "and now you're coming to Sunday lunch at one."
)


def write_entry():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
