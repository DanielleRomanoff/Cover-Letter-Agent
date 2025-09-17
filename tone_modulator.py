def select_template(tone: str):
    tone_map = {
        "executive": "base_template.txt",
        "visionary": "visionary_template.txt",
        "collaborative": "collaborative_template.txt"
    }
    return f"templates/{tone_map.get(tone, 'base_template.txt')}"
