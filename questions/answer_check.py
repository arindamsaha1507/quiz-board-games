import unicodedata


def words(text: str) -> list[str]:
    text = unicodedata.normalize("NFC", text.casefold())
    kept = (c if unicodedata.category(c)[0] in "LMN" else " " for c in text)
    return "".join(kept).split()

def check_answer(response: str, presets: list[str], keywords: list[str]) -> str:
    """Return 'correct', 'keyword_match' or 'review'."""
    given = words(response)

    if given and any(given == words(preset) for preset in presets):
        return "correct"

    wanted = [word for keyword in keywords for word in words(keyword)]
    if wanted and all(word in given for word in wanted):
        return "keyword_match"

    return "review"