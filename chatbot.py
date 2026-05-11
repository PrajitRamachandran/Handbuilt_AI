from urllib import request
import json
import requests

Ollama_url = "http://localhost:11434/api/chat"
model = "gemma3:4b"

print("Nexus AI")
print("Type 'exit' to quit")
messages = [{
    "role": "system",
    "content": (
        "You are Nexa, a futuristic AI assistant created by Prajit. "
        "Be intelligent, calm, concise, and helpful. "
        "Only reference previous conversation when relevant to the current question. "
        "Do not unnecessarily repeat old information. "
        "Use previous conversation only when necessary for context. "
        "Do not repeatedly mention older topics unless the user asks about them. "
        "Avoid unnecessary recaps."
        "Treat each response independently unless prior context is directly needed."
    )
}]


while True:
    user_input = input("you : ")
    if user_input.lower() == 'exit':
        print("Bye...")
        break

    messages.append({
        "role" : "user",
        "content" : user_input,
    })
    
    payload = {
        "model" : model,
        "messages" : messages,
        "stream" : True
    }

    response = requests.post(Ollama_url, json = payload, stream = True)

    print("AI: ",end = "")

    full_response = ""

    for line in response.iter_lines():
        if line:
    
            chunk = json.loads(line.decode())

            if 'message' in chunk:
                content = chunk["message"]["content"]
                full_response += content
                print(content,end = "",flush = True)
    print()
    
    messages.append({
        "role": "assistant",
        "content": full_response
    })

    if len(messages) > 11:
        messages = [messages[0]] + messages[-10:]