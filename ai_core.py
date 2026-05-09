# ============================================
# PROGETTO ANALIZZATORE AI
# ai_core.py
# ============================================

import anthropic
from dotenv import load_dotenv
import os

# Carica la API Key dal file .env
load_dotenv()

# Crea il client Anthropic
client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

def chiama_ai(testo, comando):
    messaggio = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": f"{comando} questo testo: {testo}"
            }
        ]
    )
    return messaggio.content[0].text

if __name__ == "__main__":
    risposta = chiama_ai(
        "Python è un linguaggio molto usato nell'AI.",
        "riassumi"
    )
    print(risposta)