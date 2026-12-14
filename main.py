"""One funny line about daily life with an AI assistant.

Life with an assistant is a parade of small surrenders:
it books the appointments, orders the food, remembers the
things we forget, and then still pauses to ask a question
so ordinary that the whole illusion wobbles for a second.
Flossing is the perfect ending for that build-up because
it is tiny, personal and impossible to delegate properly.
The assistant can manage a calendar and a grocery list,
yet the most human moment is it checking on a habit that
only the person in the mirror can actually do each night.
That contrast between competence and care carries the joke,
and it lands because the question is asked with real concern.
"""

from pathlib import Path

ENTRY = "My AI assistant scheduled my dentist, ordered my groceries, and still asked me if I was sure about flossing."


def ai_life_line_fits_the_cap(text: str) -> bool:
    """Check the line is one line inside 140 characters.

    The bounty caps this line at 140 characters and wants
    one original funny line about life with AI assistants,
    so the helper rejects newlines and any version losing
    the dentist, groceries or flossing beats in the line.
    """
    return (
        "\n" not in text
        and len(text) <= 140
        and text.count(".") == 1
        and "dentist" in text
        and "groceries" in text
        and "flossing" in text
    )


def ai_life_signature() -> str:
    """Return a compact signature built from the entry itself.

    The signature mixes the character length with the word
    count, so a quick glance can tell whether the one-liner
    still has the same shape without printing it in full.
    The prefix marks it as this life-with-AI line here.
    """
    words = ENTRY.split()
    return f"ai-life:{len(ENTRY)}chars:{len(words)}words"


def main() -> None:
    assert ai_life_line_fits_the_cap(ENTRY), "entry must be one line within 140 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
