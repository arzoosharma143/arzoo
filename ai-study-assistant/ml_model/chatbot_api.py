"""
chatbot_api.py
Flask backend that loads the trained ML model and serves chat responses
to the HTML/CSS/JS frontend via a REST endpoint.

Run:
    pip install flask flask-cors joblib scikit-learn
    python train_model.py      # trains and saves the model first
    python chatbot_api.py      # starts the API on http://localhost:5000
"""

import random
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

model = joblib.load("study_assistant_model.pkl")
responses = joblib.load("responses.pkl")

CONFIDENCE_THRESHOLD = 0.25
FALLBACK_RESPONSES = [
    "I'm not totally sure I understood that. Could you rephrase, or tell me which subject you need help with?",
    "Hmm, I didn't quite catch that. Try asking about study tips, exam prep, or a specific subject like Math or Science."
]


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    message = (data.get("message") or "").strip()

    if not message:
        return jsonify({"response": "Please type a message so I can help!"})

    predicted_tag = model.predict([message.lower()])[0]
    probabilities = model.predict_proba([message.lower()])[0]
    confidence = max(probabilities)

    if confidence < CONFIDENCE_THRESHOLD:
        reply = random.choice(FALLBACK_RESPONSES)
    else:
        reply = random.choice(responses[predicted_tag])

    return jsonify({
        "response": reply,
        "intent": predicted_tag,
        "confidence": round(float(confidence), 2)
    })


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
