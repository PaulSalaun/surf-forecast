from mistralai import Mistral
import os


def genAI():
    with Mistral(
            api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:
        res = mistral.chat.complete(model="mistral-small-latest", messages=[
            {
                "content": "Donne moi la taille des vagues à Manu Bay le 15/02/2026 à 16h00 en une phrase",
                "role": "user",
            },
        ], stream=False)
        return res
