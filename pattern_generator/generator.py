from itertools import cycle, islice

WORDS = {"S": "soft", "T": "tough"}


def generate(pattern: str, count: int) -> str:
    """Generate a sentence containing count words from a repeating S/T pattern."""

    if not isinstance(pattern, str):
        raise TypeError("Pattern must be a string.")

    if not pattern or set(pattern) - WORDS.keys():
        raise ValueError("Pattern must contain only S and T.")

    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError("Count must be an integer.")

    if count < 1:
        raise ValueError("Count must be positive.")

    words = [WORDS[char] for char in islice(cycle(pattern), count)]

    if len(words) == 1:
        return f"{words[0].capitalize()}."

    return f"{', '.join(words[:-1]).capitalize()} and {words[-1]}."
