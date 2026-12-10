"""Write It Down Before You Buy.

A short letter for a friend after their first crypto mistake.
Deterministic, standard-library only, and no network access.
"""

from pathlib import Path

ENTRY = """Hey. I know that sick, quiet feeling after the chart drops and you keep refreshing like the numbers might apologize. I've sat there too. You're not foolish; you just met the part of crypto nobody posts about.
Keep the one lesson: before you buy, write down why, and how much you can lose without losing sleep. If you can't write it plainly, don't buy it yet.
Then close the app tonight. Eat something, text me tomorrow, and we'll look at it with clear eyes. One bad trade is a chapter, not your whole story. I'm still in your corner."""


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    content = ENTRY + "\n"
    output_path.write_text(content, encoding="utf-8")

    read_back = output_path.read_text(encoding="utf-8")
    assert read_back == content
    assert 1 <= len(read_back) <= 700

    print(f"Wrote {len(read_back)} characters to {output_path}")


if __name__ == "__main__":
    main()
