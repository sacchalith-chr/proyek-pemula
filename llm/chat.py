from ai_client import kirim_prompt
from config import MODEL, ALIASES

class ChatSession:
    def __init__(self, model=MODEL):
        self.model = model
        self.history = []

    def ganti_model(self, nama):
        self.model = ALIASES.get(nama, nama)  

    def reset(self):
        self.history = []

    def tanya(self, prompt):
        self.history.append({"role": "user", "content": prompt})
        data = kirim_prompt(self.model, self.history)

        if "choices" not in data:               
            self.history.pop()                  
            return f"Error: {data}"

        teks = data["choices"][0]["message"]["content"]
        self.history.append({"role": "assistant", "content": teks})
        return teks