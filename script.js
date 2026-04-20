document.addEventListener('DOMContentLoaded', () => {
    // Chatbot UI elements
    const chatToggle = document.getElementById('chatbot-toggle');
    const chatContainer = document.getElementById('chat-container');
    const closeChat = document.getElementById('close-chat');
    
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');

    let isFirstOpen = true;

    // Toggle Chatbot Window
    chatToggle.addEventListener('click', () => {
        chatContainer.classList.remove('closed');
        if (isFirstOpen) {
            triggerGreeting();
            isFirstOpen = false;
        }
        userInput.focus();
    });

    closeChat.addEventListener('click', () => {
        chatContainer.classList.add('closed');
    });

    function triggerGreeting() {
        const greeting = "Hello! I am your EdTech EdOps Assistant. How can I help you manage the infrastructure today?";
        setTimeout(() => addMessage(greeting, 'bot', true), 300);
    }

    // Handle Chat submission
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const message = userInput.value.trim();
        if (!message) return;

        // Add user message
        addMessage(message, 'user');
        userInput.value = '';

        // Add typing indicator
        const typingId = showTypingIndicator();

        try {
            // Send request to python backend
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message })
            });

            if (!response.ok) throw new Error('Network response was not ok');
            
            const data = await response.json();
            
            // Remove typing indicator and show response
            removeTypingIndicator(typingId);
            addMessage(data.response, 'bot', true);
            
        } catch (error) {
            console.error('Error:', error);
            removeTypingIndicator(typingId);
            addMessage("Error connecting to server. Please ensure the backend is running locally.", 'bot', false);
        }
    });

    function addMessage(text, sender, simulateTyping = false) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${sender}`;
        
        if (simulateTyping && sender === 'bot') {
            chatBox.appendChild(msgDiv);
            scrollToBottom();
            
            let i = 0;
            const delay = 15; // ms per character
            
            function typeWriter() {
                if (i < text.length) {
                    msgDiv.innerHTML += text.charAt(i);
                    i++;
                    setTimeout(typeWriter, delay);
                } else {
                    scrollToBottom();
                }
            }
            typeWriter();
        } else {
            msgDiv.textContent = text;
            chatBox.appendChild(msgDiv);
        }
        
        scrollToBottom();
    }

    function showTypingIndicator() {
        const id = 'typing-' + Date.now();
        const wrapper = document.createElement('div');
        wrapper.className = 'typing-indicator';
        wrapper.id = id;
        wrapper.innerHTML = '<span></span><span></span><span></span>';
        chatBox.appendChild(wrapper);
        scrollToBottom();
        return id;
    }

    function removeTypingIndicator(id) {
        const el = document.getElementById(id);
        if (el) el.remove();
    }

    function scrollToBottom() {
        chatBox.scrollTop = chatBox.scrollHeight;
    }
});
