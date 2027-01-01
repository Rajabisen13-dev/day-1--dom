
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const messages = document.getElementById("messages");

function sendMessage() {

    const text = messageInput.value.trim();

    if (text === "") {
        return;
    }

    const message = document.createElement("div");

    message.classList.add("message", "sent");

    const time = new Date().toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit"
    });

    message.innerHTML = `
        ${text}
        <small>${time}</small>
    `;

    messages.appendChild(message);

    messageInput.value = "";

    messages.scrollTop = messages.scrollHeight;
}

sendBtn.addEventListener("click", sendMessage);

messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

function openChat(name) {

    document.getElementById("chatName").innerText = name;

    document.getElementById("chatAvatar").innerText =
        name.charAt(0);

    messages.innerHTML = "";

    const welcome = document.createElement("div");

    welcome.classList.add("message", "received");

    welcome.innerHTML = `Hello! Welcome to ${name}'s chat.`;

    messages.appendChild(welcome);

    document.querySelectorAll(".contact").forEach(contact => {
        contact.classList.remove("active");
    });

    event.currentTarget.classList.add("active");
}

document.getElementById("search").addEventListener("input", function() {

    const value = this.value.toLowerCase();

    document.querySelectorAll(".contact").forEach(contact => {

        const name = contact.querySelector("h3").innerText.toLowerCase();

        contact.style.display = name.includes(value) ? "flex" : "none";

    });

});
