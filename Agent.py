import requests 
import json
from ollama import chat  

URL = "http://192.168.0.18:11434/api/chat"

messages = [
    {"role" : "system" ,  "content" : "You are a helpful assistant."},
]
content = ''

while True :
    prompt = input("\n> ")

    messages.append({"role" : "user" , "content" : str(prompt)})

    payload = {
        "model":'qwen2.5:3b',
        "messages" : messages,
        "stream":True,
    }

    resp = requests.post(URL,json=payload,stream=True,timeout=120)
    resp.raise_for_status()
    for line in resp.iter_lines():
        if not line :
            continue
            
        dl = line.decode("utf-8")
        data = json.loads(dl)
        content += data["message"]["content"]
        print(data["message"]["content"],end="",flush=True)
        if data["done"] == True :
            messages.append({"role" : "assistant" ,  "content" : content},)
            content = ''

    
