from chat import ChatSession

sesi = ChatSession()
print(f"Model: {sesi.model}  |  /model <nama>, /reset, bye")

while True:
    teks = input("Prompt: ").strip()
    if not teks:
        continue
    if teks.lower() == "bye":
        break

    if teks.startswith("/model"):
        bagian = teks.split(maxsplit=1)
        if len(bagian) == 2:
            sesi.ganti_model(bagian[1])
        print("Model sekarang:", sesi.model)
    elif teks == "/reset":
        sesi.reset()
        print("Riwayat dikosongkan.")
    else:
        print(sesi.tanya(teks))