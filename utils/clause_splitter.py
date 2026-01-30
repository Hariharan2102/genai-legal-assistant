import re

def split_clauses(text):
    # Split by numbered clauses or ALL CAPS headings
    pattern = r'\n(?=\d+\.\s)|\n(?=[A-Z ]{5,}\n)'
    clauses = re.split(pattern, text)

    cleaned = []
    for c in clauses:
        c = c.strip()
        if len(c) > 50:  # ignore very small junk
            cleaned.append(c)

    return cleaned
