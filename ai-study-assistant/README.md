# StudyBuddy — AI Study Assistant

A simple AI study assistant with three parts:

1. **system_prompt.txt** — a ready-to-use system prompt if you want to plug this into an LLM (e.g. the Claude or OpenAI API) instead of / alongside the ML model.
2. **frontend/** — HTML, CSS, and JS chat UI.
3. **ml_model/** — a real ML model (TF-IDF + Logistic Regression, via scikit-learn) trained on study-related intents, served through a Flask API.

## How it works
The frontend sends the user's message to a Flask backend (`chatbot_api.py`). The backend uses a **trained ML classifier** to predict the intent (e.g. `study_tips`, `motivation`, `subject_math`) and returns a matching response.

## Setup & Run

### 1. Install dependencies
```bash
pip install scikit-learn joblib flask flask-cors
```

### 2. Train the ML model
```bash
cd ml_model
python train_model.py
```
This creates `study_assistant_model.pkl` and `responses.pkl`.

### 3. Start the backend API
```bash
python chatbot_api.py
```
Runs on `http://localhost:5000`.

### 4. Open the frontend
Open `frontend/index.html` in your browser (or serve it with a simple local server, e.g. `python -m http.server` from the `frontend` folder). It will talk to the backend automatically.

## Extending it
- Add more intents/patterns to `ml_model/intents.json` and retrain to make the bot smarter.
- Swap the ML classifier for an LLM call (using `system_prompt.txt`) for open-ended questions the intent model doesn't cover.
- Add subjects, flashcards, or a quiz mode as new intents or new UI panels.
