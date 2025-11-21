// ABRIR / CERRAR CHATBOT
function toggleChatbot() {
    const body = document.getElementById("chatbot-body");
    body.style.display = body.style.display === "flex" ? "none" : "flex";
}

// ENVIAR MENSAJE AL BACKEND
async function sendMessage() {
    const input = document.getElementById("chatbot-input");
    const messages = document.getElementById("chatbot-messages");

    const text = input.value.trim();
    if (text === "") return;

    // Mostrar mensaje del usuario
    const userMsg = document.createElement("div");
    userMsg.classList.add("message-user");
    userMsg.textContent = text;
    messages.appendChild(userMsg);

    input.value = "";
    messages.scrollTop = messages.scrollHeight;

    try {
        // Llamada al backend FastAPI (CORREGIDO)
        const response = await fetch("http://127.0.0.1:8000/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text })  // <-- CORREGIDO
        });

        const data = await response.json();

        // Mensaje del bot
        const botMsg = document.createElement("div");
        botMsg.classList.add("message-bot");
        botMsg.textContent = data.reply || "No hubo respuesta del servidor.";
        messages.appendChild(botMsg);

        messages.scrollTop = messages.scrollHeight;

    } catch (error) {
        console.error("Error:", error);

        const botMsg = document.createElement("div");
        botMsg.classList.add("message-bot");
        botMsg.textContent = "Error de conexión con el servidor.";
        messages.appendChild(botMsg);
    }
}
