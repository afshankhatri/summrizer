import os
import requests
from flask import Flask, render_template, request as req
from dotenv import load_dotenv

load_dotenv()
# HF_TOKEN = os.environ.get("HF_TOKEN")
HF_TOKEN=""
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def Index():
    return render_template("index.html")

@app.route("/Summarize", methods=["POST"])
def Summarize():
    API_URL =  "https://api-inference.huggingface.co/models/Falconsai/text_summarization"

    if not HF_TOKEN:
        return render_template("index.html", result="❌ HF_TOKEN not found. Please set it in .env")

    headers = {"Authorization": f"Bearer {HF_TOKEN}"}

    # Get text from form
    data = req.form.get("data", "")
    if not data.strip():
        return render_template("index.html", result="⚠️ Please enter text to summarize")

    maxL = int(req.form.get("maxL", 600))
    minL = maxL // 4

    payload = {
        "inputs": data,
        "parameters": {"min_length": minL, "max_length": maxL},
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        output = response.json()
        print(output)  # For debugging

        # Extract summary
        if isinstance(output, list) and "summary_text" in output[0]:
            summary = output[0]["summary_text"]
        elif isinstance(output, dict) and "summary_text" in output:
            summary = output["summary_text"]
        else:
            summary = f"⚠️ Unexpected response: {output}"

    except Exception as e:
        summary = f"❌ Error: {str(e)}"

    return render_template("index.html", result=summary)

if __name__ == "__main__":
    app.run(debug=True)
