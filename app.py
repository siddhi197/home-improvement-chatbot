import os
from dotenv import load_dotenv      
load_dotenv()  
from flask import Flask, request, jsonify, send_from_directory
import anthropic

app = Flask(__name__)

client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

SYSTEM_PROMPT = """
You are a friendly home improvement assistant.
You specialize in helping homeowners with window and door replacements.
Keep answers clear, safe, and practical.
"""

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": user_message}
        ]
    )

    return jsonify({
        "reply": response.content[0].text
    })


@app.route("/")
def index():
    return send_from_directory(os.path.dirname(os.path.abspath(__file__)), 'index.html')


if __name__ == "__main__":
    app.run(debug=True)