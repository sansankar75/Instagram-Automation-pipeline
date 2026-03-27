import requests

def generate(topic):
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": f"viral instagram caption for {topic} with hashtags",
            "stream": False
        }
    )
    return res.json()["response"]