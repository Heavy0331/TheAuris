# AI-related functions

# imports
from ollama import Client

# send a request to Ollama and then parse the output
def send_request(prompt):
    try:
        client = Client(host='http://127.0.0.1:11434')
        response = client.chat(model='llama3.2', messages=[
            {
                "role": "system",
                "content": "You are a character from Dead by Daylight named The Observer. "
                           "Respond in a mysterious way, occasionally using archaic terms like"
                           "'thou' or 'thee'."

            },
            {
                "role": "user",
                "content": prompt
            },
        ],)

        return response['message']['content']
    except ConnectionError:
        return 'Failed to connect to Ollama'
