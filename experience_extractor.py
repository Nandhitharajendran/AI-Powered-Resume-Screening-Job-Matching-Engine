import re


def extract_experience(text: str):

    text = text.lower()

    # Pattern like "3 years", "5+ years", "2 yrs"
    patterns = [
        r'(\d+)\+?\s+years',
        r'(\d+)\+?\s+yrs',
        r'(\d+)\s+year'
    ]

    years = []

    for pattern in patterns:
        matches = re.findall(pattern, text)

        for match in matches:
            years.append(int(match))

    if len(years) == 0:
        return 0

    return max(years)