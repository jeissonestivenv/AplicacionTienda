function toggleChatbot() {
  const body = document.getElementById("chatbot-body");
  body.style.display = body.style.display === "flex" ? "none" : "flex";
}

async function sendMessage() {
  const input = document.getElementById("chatbot-input");
  const messages = document.getElementById("chatbot-messages");
  const text = input.value.trim();

  if (!text) return;

  messages.innerHTML += `<div class="message-user">${text}</div>`;
  messages.scrollTop = messages.scrollHeight;

  input.value = "";

  try {
    const res = await fetch(`http://127.0.0.1:8000/api/chat?q=${encodeURIComponent(text)}`);
    const data = await res.json();

    messages.innerHTML += `<div class="message-bot">${data.respuesta}</div>`;
    messages.scrollTop = messages.scrollHeight;

  } catch (error) {
    messages.innerHTML += `<div class="message-bot">Error conectando con UniBot 😢</div>`;
  }
}
