# AI-related code here
import os

# imports
from ollama import Client


def send_request(prompt):
    client = Client(host='https://simple-externally-piglet.ngrok-free.app/')
    response = client.chat(model='llama3.2', messages=[
        {
            "role": "user",
            "content": prompt
        },
    ],)

    return response['message']['content']
