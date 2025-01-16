# AI-related code here

# imports
from ollama import Client


def send_request(prompt):
    client = Client(host='https://782e-164-58-69-2.ngrok-free.app')
    response = client.chat(model='llama3.2', messages=[
        {
            "role": "user",
            "content": prompt
        },
    ],)

    return response['message']['content']
