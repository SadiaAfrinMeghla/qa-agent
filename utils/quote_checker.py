import re


def normalize(text):
    text = text.replace("’", "'").replace("‘", "'")
    text = text.replace("“", '"').replace("”", '"')
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


def find_unverified_quotes(requirement, report):
    source = normalize(requirement)
    missing = []
    for line in report.splitlines():
        if "**Source:**" not in line:
            continue
        line = line.replace("“", '"').replace("”", '"')
        for quote in re.findall(r'"([^"]{8,})"', line):
            if normalize(quote) not in source:
                missing.append(quote)
    return missing
