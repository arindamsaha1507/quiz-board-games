from collections import Counter


def letter_colours(guess: str, answer: str) -> list[str]:
    """Colour each letter; guess and answer must be the same length."""
    guess, answer = guess.upper(), answer.upper()
    colours = ["grey"] * len(answer)
    unmatched = Counter()

    for i, (g, a) in enumerate(zip(guess, answer)):
        if g == a:
            colours[i] = "green"
        else:
            unmatched[a] += 1

    for i, g in enumerate(guess):
        if colours[i] != "green" and unmatched[g] > 0:
            colours[i] = "yellow"
            unmatched[g] -= 1

    return colours
