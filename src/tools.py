import requests
import os
from dotenv import load_dotenv

load_dotenv()

LM_URL = os.getenv("LM_STUDIO_URL")

def ask_llm(question):

    payload = {
        "model": "local-model",
        "messages": [
            {"role": "user", "content": question}
        ]
    }

    response = requests.post(LM_URL, json=payload)

    return response.json()["choices"][0]["message"]["content"]