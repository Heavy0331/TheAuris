# AI-related functions

# imports
from ollama import Client


def send_request(prompt):
    client = Client(host='https://127.0.0.1:11434')
    response = client.chat(model='llama3.2', messages=[
        {
            "role": "user",
            "content": prompt
        },
    ],)

    return response['message']['content']
