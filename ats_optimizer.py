def inject_keywords(text: str, keywords: list):
    for kw in keywords:
        if kw.lower() not in text.lower():
            text += f" {kw}"
    return text

def score_alignment(text: str, keywords: list):
    return sum(1 for kw in keywords if kw.lower() in text.lower()) / len(keywords)
