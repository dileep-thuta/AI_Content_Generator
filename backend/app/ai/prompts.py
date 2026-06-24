def build_prompt(
    content_type,
    topic,
    keywords,
    tone,
    word_count
):
    return f"""
Generate a {content_type}

Topic:
{topic}

Keywords:
{keywords}

Tone:
{tone}

Length:
Approximately {word_count} words.

Return only the generated content.
"""