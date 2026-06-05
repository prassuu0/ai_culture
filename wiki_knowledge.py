import wikipedia

def get_cultural_info(topic):
    try:
        wikipedia.set_lang("en")

        return {
            "title": wikipedia.page(topic).title,
            "summary": wikipedia.summary(topic, sentences=5),
            "content": wikipedia.page(topic).content[:2000]
        }

    except Exception:
        return {
            "title": topic,
            "summary": "No Wikipedia data found.",
            "content": ""
        }