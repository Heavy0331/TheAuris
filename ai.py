# AI-related code here

# imports
import requests

def send_ai_request(prompt):
    # construct a JSON query

    request = requests.post(
        "http://127.0.0.1:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        },
    )
    request.raise_for_status()
