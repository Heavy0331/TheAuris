# AI-related functions

# imports
from ollama import Client

# send a request to Ollama and then parse the output
def send_request(prompt):
    client = Client(host='http://127.0.0.1:11434')
    response = client.chat(model='llama3.2', messages=[
        {
            "role": "user",
            "content": prompt
        },
    ],)

    return response['message']['content']
