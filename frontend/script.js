// ======================================
// StudentAI - Frontend JavaScript
// ======================================

const API_URL = "http://127.0.0.1:8000/chat";

const chatBox = document.getElementById("chatBox");
const messageInput = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const typingIndicator = document.getElementById("typingIndicator");


// ======================================
// Send Message
// ======================================

async function sendMessage() {

    const message = messageInput.value.trim();

    if (message === "") {
        return;
    }

    // Show user message
    addMessage(message, "user");

    // Clear input
    messageInput.value = "";

    // Disable button
    sendButton.disabled = true;

    // Show typing indicator
    typingIndicator.style.display = "block";

    try {

        const response = await fetch(API_URL, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        });


        if (!response.ok) {
            throw new Error(
                "Server error: " + response.status
            );
        }


        const data = await response.json();

        let botReply = "";


        // String response
        if (typeof data.reply === "string") {

            botReply = data.reply;

        }

        // Array response
        else if (Array.isArray(data.reply)) {

            botReply = data.reply
                .map(item => {

                    if (typeof item === "string") {
                        return item;
                    }

                    if (
                        item &&
                        typeof item.text === "string"
                    ) {
                        return item.text;
                    }

                    return "";

                })
                .join("\n");

        }

        // Other response type
        else if (data.reply !== undefined) {

            botReply = String(data.reply);

        }


        if (botReply.trim() !== "") {

            addMessage(
                botReply,
                "bot"
            );

        }

        else {

            addMessage(
                "StudentAI returned an empty response.",
                "bot"
            );

        }

    }

    catch (error) {

        console.error("Frontend Error:", error);

        addMessage(
            "Sorry, I couldn't connect to StudentAI.",
            "bot"
        );

    }

    finally {

        typingIndicator.style.display = "none";

        sendButton.disabled = false;

        messageInput.focus();

        scrollToBottom();

    }

}


// ======================================
// Add Message
// ======================================

function addMessage(message, sender) {

    const messageDiv =
        document.createElement("div");

    messageDiv.classList.add("message");


    if (sender === "user") {

        messageDiv.classList.add(
            "user-message"
        );

    }

    else {

        messageDiv.classList.add(
            "bot-message"
        );

    }


    // Avatar
    const avatar =
        document.createElement("div");

    avatar.classList.add("avatar");

    avatar.textContent =
        sender === "user"
            ? "👤"
            : "🤖";


    // Content
    const content =
        document.createElement("div");

    content.classList.add(
        "message-content"
    );


    // Name
    const name =
        document.createElement("strong");

    name.textContent =
        sender === "user"
            ? "You"
            : "StudentAI";


    // Message text
    const text =
        document.createElement("p");

    text.textContent = message;


    // Build message
    content.appendChild(name);

    content.appendChild(text);

    messageDiv.appendChild(avatar);

    messageDiv.appendChild(content);

    chatBox.appendChild(messageDiv);


    scrollToBottom();

}


// ======================================
// Send Button
// ======================================

sendButton.addEventListener(
    "click",
    sendMessage
);


// ======================================
// Enter Key
// ======================================

messageInput.addEventListener(
    "keydown",
    function(event) {

        if (event.key === "Enter") {

            event.preventDefault();

            if (!sendButton.disabled) {
                sendMessage();
            }

        }

    }
);


// ======================================
// Scroll
// ======================================

function scrollToBottom() {

    chatBox.scrollTop =
        chatBox.scrollHeight;

}


// ======================================
// Initial Focus
// ======================================

messageInput.focus();