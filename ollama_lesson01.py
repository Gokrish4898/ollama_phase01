import ollama

res = ollama.chat(
    model="llama3.2",
    messages=[{
        "role":"user",
        "content":"explain what is machine learning"
    }]
)

print(res["message"]["content"])