import re

def summarize_post(title, text):
    """
    Simple local summarizer:
    - If body exists, return first sentence
    - Else compress title
    """
    if text:
        sentences = re.split(r'(?<=[.!?])\s+', text.strip())
        return sentences[0] if sentences else title
    else:
        return title[:120] + "..." if len(title) > 120 else title
