from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_llm(text, mode="auto"):

    if mode == "english":
        system_prompt = "Reply only in English."

    elif mode == "hindi":
        system_prompt = "Reply only in Hindi."

    elif mode == "telugu":
        system_prompt = "Reply only in Telugu."

    elif mode == "tamil":
        system_prompt = "Reply only in Tamil."

    elif mode == "kannada":
        system_prompt = "Reply only in Kannada."

    elif mode == "marathi":
        system_prompt = "Reply only in Marathi."

    elif mode == "bengali":
        system_prompt = "Reply only in Bengali."

    elif mode == "malayalam":
        system_prompt = "Reply only in Malayalam."

    else:
        system_prompt = """
        Detect the user's language automatically and reply in the same language.
        """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content