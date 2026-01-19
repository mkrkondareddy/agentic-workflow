import requests 
from pprint import pprint

url = "http://localhost:11434/api/chat"

payload = {
    "model": "smollm2",
    "stream": False,
    "messages": [
        {
            "role": "user",
            "content": "Write a poem about DevOps"
        }
    ]
}

response  = requests.post(url=url, json=payload)
response = response.json()

pprint(response["message"]["content"])