from ollama import chat
import argparse
from pprint import pprint
import json

parser = argparse.ArgumentParser(prog='ollama-chat')
parser.add_argument('question', help='enter your question for the model')
args = parser.parse_args()

question = args.question

model = "smollm2"
messages = [
    {
        'role': 'user',
        'content': question
    }
]

response = chat(model=model, messages=messages)
response = response.model_dump()
pprint(response["message"]["content"])