# AI-related functions

# imports
from ollama import Client
import data
import httpx
import re


# send a request to Ollama and then parse the output
def send_request(prompt):
    try:
        client = Client(host='http://127.0.0.1:11434')

        # make the beginning letter lowercase to make parsing easier
        lower_prompt = prompt[0].lower() + prompt[1:]


        def extract_perk_info():
            match = re.search(r"[A-Z][a-z]+(?:['-]?[a-z]+)?", lower_prompt)
            if match:
                extracted_perk = data.get_perk_description(match.group())
                return extracted_perk
            else:
                return "nonexistent or invalid perk."


        # parse prompt
        extracted_perk_info = extract_perk_info()

        response = client.chat(model='llama3.2', messages=[
            {
                "role": "system",
                "content": "You are an AI chatbot that is designed to assist players of Dead by Daylight with "
                           "general knowledge. If at any point, the prompt contains the literal words: "
                           "'nonexistent or invalid perk.', "
                           "inform the user they have entered an invalid perk and should try to fix their query."
            },
            {
                "role": "user",
                "content": prompt
            },
            {
                "role": "user",
                "content": extracted_perk_info
            },
        ],)

        return response['message']['content']
    except (ConnectionError, httpx.ConnectError):
        return 'Failed to connect to Ollama'