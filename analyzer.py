import re

def parse_nutrition(text):
    nutrition = {
        "Protein": 0,
        "Fat": 0,
        "Sugar": 0,
        "Sodium": 0,
        "Fiber": 0
    }

    text = text.lower()

    patterns = {
        "Protein": r"protein\s*[:\-]?\s*(\d+)",
        "Fat": r"fat\s*[:\-]?\s*(\d+)",
        "Sugar": r"sugar\s*[:\-]?\s*(\d+)",
        "Sodium": r"sodium\s*[:\-]?\s*(\d+)",
        "Fiber": r"fiber\s*[:\-]?\s*(\d+)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        if match:
            nutrition[key] = int(match.group(1))

    return nutrition
