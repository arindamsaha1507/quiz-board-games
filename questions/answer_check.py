import re


def words(text: str) -> list[str]:
    return re.findall(r"\w+", text.casefold())


def check_answer(response: str, presets: list[str], keywords: list[str]) -> str:
    """Return 'correct', 'keyword_match' or 'review'."""
    given = words(response)

    if given and any(given == words(preset) for preset in presets):
        return "correct"

    wanted = [word for keyword in keywords for word in words(keyword)]
    if wanted and all(word in given for word in wanted):
        return "keyword_match"

    return "review"