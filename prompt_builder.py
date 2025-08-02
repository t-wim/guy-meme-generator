def build_prompt(pose: str, tone: str, obj: str = None) -> str:
    """
    Erstellt einen standardisierten Bildprompt für Guy-Memes im minimalistischen Stil.
    """
    base = "clean vector line style, no shading, no background. expressive but minimal."
    guy = f"stickman 'Guy' is {pose}, tone: {tone}"
    if obj:
        guy += f", interacting with {obj}"
    return f"{guy}. {base}"
