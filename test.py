
import requests

HF_TOKEN = ""  # replace with your actual token
API_URL = "https://api-inference.huggingface.co/models/Falconsai/text_summarization"

headers = {"Authorization": f"Bearer {HF_TOKEN}"}
data = {"inputs": "Hugging Face is amazing for AI developers."}

response = requests.post(API_URL, headers=headers, json=data)
print(response.json())
