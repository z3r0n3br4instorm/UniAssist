import ollama
print("Test")
ollama.create(model='Rigel_Monologue_Decision', from_='llama3.2', system="you are allowed to only say Yes or No, nothing else")
