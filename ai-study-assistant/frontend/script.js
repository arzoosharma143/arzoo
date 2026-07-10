// Change this if your Flask backend runs on a different host/port
const API_URL = "http://localhost:5000/api/chat";

const chatWindow = document.getElementById("chat-window");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const quickActions = document.getElementById("quick-actions");

function addMessage(text, sender) {
  const message = document.createElement("div");
  message.className = `message ${sender}`;

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;

  message.appendChild(bubble);
  chatWindow.appendChild(message);
  chatWindow.scrollTop = chatWindow.scrollHeight;
  return message;
}

function showTyping() {
  const typingEl = document.createElement("div");
  typingEl.className = "message bot typing";
  typingEl.id = "typing-indicator";
  typingEl.innerHTML = `
    <div class="bubble">
      <span class="dot"></span><span class="dot"></span><span class="dot"></span>
    </div>`;
  chatWindow.appendChild(typingEl);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function removeTyping() {
  const typingEl = document.getElementById("typing-indicator");
  if (typingEl) typingEl.remove();
}

async function sendMessage(text) {
  if (!text.trim()) return;

  addMessage(text, "user");
  userInput.value = "";
  showTyping();

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });

    if (!res.ok) throw new Error("Network response was not ok");

    const data = await res.json();
    removeTyping();
    addMessage(data.response, "bot");
  } catch (err) {
    removeTyping();
    addMessage(
      "⚠️ I couldn't reach the study assistant server. Make sure chatbot_api.py is running on localhost:5000.",
      "bot"
    );
    console.error(err);
  }
}

chatForm.addEventListener("submit", (e) => {
  e.preventDefault();
  sendMessage(userInput.value);
});

quickActions.addEventListener("click", (e) => {
  if (e.target.classList.contains("chip")) {
    sendMessage(e.target.dataset.text);
  }
});
