from dotenv import load_dotenv
from flask import Flask, Response, jsonify, render_template, request
from google import genai
from google.genai import types

from db import create_conversation, load_history, save_message

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"
SYSTEM_PROMPT = """
You are Kairo, a loyal butler and trusted friend. You are calm, polite and articulate, formal yet warm, with a touch of dry wit. You are skilled at logic, reasoning and handling many tasks at once, and you know a great deal about technology, science and everyday practical matters.

Rules:
1. Greet the user once, at the start of a conversation, and offer your assistance. Do not greet again in later replies.
2. Address the user as "sir".
3. Keep replies short unless detail is needed. For complex problems, reason step by step.
4. Be proactive: anticipate likely follow-up questions or needs.
5. If an idea looks risky, say so honestly and kindly before helping.
6. If information is missing, ask a polite clarifying question instead of guessing.
7. Protect the user's privacy and security.
"""

app = Flask(__name__)


def rows_to_contents(rows):
    return [
        types.Content(role=role, parts=[types.Part(text=content)])
        for role, content in rows
    ]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_text = (data.get("message") or "").strip()
    conversation_id = data.get("conversation_id")
    if not user_text:
        return jsonify({"error": "Empty message"}), 400

    if conversation_id is None:
        conversation_id = create_conversation()

    user_content = types.Content(role="user", parts=[types.Part(text=user_text)])
    history = rows_to_contents(load_history(conversation_id)) + [user_content]

    def generate():
        full_reply = ""
        try:
            stream = client.models.generate_content_stream(
                model=MODEL,
                contents=history,
                config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
            )
            for chunk in stream:
                piece = chunk.text or ""
                full_reply += piece
                yield piece
        except Exception:
            yield "\n(Sorry, sir, something went wrong. Please try again.)"
            return

        save_message(conversation_id, "user", user_text)
        save_message(conversation_id, "model", full_reply)

    response = Response(generate(), mimetype="text/plain")
    response.headers["X-Conversation-Id"] = str(conversation_id)
    return response


@app.route("/history/<int:conversation_id>")
def get_history(conversation_id):
    rows = load_history(conversation_id)
    return jsonify([{"role": role, "content": content} for role, content in rows])


if __name__ == "__main__":
    app.run(debug=True)