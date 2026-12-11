from config import API_KEY, BASE_URL, MAX_TOKEN
import requests

def kirim_prompt(model, prompt):

    r = requests.post(

        url=f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": model,
            "messages": prompt,
            "max_tokens": MAX_TOKEN,

        },
        timeout=30
    )
    return r.json()