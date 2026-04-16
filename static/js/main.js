document.addEventListener('DOMContentLoaded', () => {
    // Navigation Toggle
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('.nav-links');

    hamburger.addEventListener('click', () => {
        navLinks.classList.toggle('active');
        hamburger.classList.toggle('active');
    });

    // Close mobile menu when clicking a link
    document.querySelectorAll('.nav-links li a').forEach(link => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('active');
            hamburger.classList.remove('active');
        });
    });

    // Smooth Scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });

    // Chatbot Functionality
    const chatToggle = document.getElementById('chatToggle');
    const chatWindow = document.getElementById('chatWindow');
    const closeChat = document.getElementById('closeChat');
    const messageInput = document.getElementById('messageInput');
    const sendBtn = document.getElementById('sendBtn');
    const chatMessages = document.getElementById('chatMessages');

    // Toggle Chat Window
    chatToggle.addEventListener('click', () => {
        chatWindow.classList.toggle('active');
    });

    closeChat.addEventListener('click', () => {
        chatWindow.classList.remove('active');
    });

    // Navbar Chat Link
    const navChatLink = document.getElementById('navChatLink');
    if (navChatLink) {
        navChatLink.addEventListener('click', (e) => {
            e.preventDefault();
            chatWindow.classList.toggle('active');
            // Close mobile menu if open
            navLinks.classList.remove('active');
            hamburger.classList.remove('active');
        });
    }

    // Send Message Function
    async function sendMessage() {
        const message = messageInput.value.trim();
        if (!message) return;

        // Add User Message
        addMessage(message, true);
        messageInput.value = '';

        // Add Loading Indicator
        const loadingId = addLoading();

        try {
            const response = await fetch('/api/ask', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ question: message })
            });

            const data = await response.json();

            // Remove Loading Indicator
            removeLoading(loadingId);

            if (data.success) {
                addMessage(data.response);
            } else {
                addMessage(`❌ Error: ${data.error}`);
            }
        } catch (error) {
            removeLoading(loadingId);
            addMessage(`❌ Network Error: ${error.message}`);
        }
    }

    // Helper: Add Message to UI
    function addMessage(content, isUser = false) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        // Convert newlines to breaks for bot messages
        contentDiv.innerHTML = isUser ? content : content.replace(/\n/g, '<br>');

        messageDiv.appendChild(contentDiv);
        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Helper: Add Loading Indicator
    function addLoading() {
        const id = 'loading-' + Date.now();
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message bot-message';
        messageDiv.id = id;

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.innerHTML = '<i class="fas fa-ellipsis-h fa-beat"></i>';

        messageDiv.appendChild(contentDiv);
        chatMessages.appendChild(messageDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
        return id;
    }

    // Helper: Remove Loading Indicator
    function removeLoading(id) {
        const element = document.getElementById(id);
        if (element) element.remove();
    }

    // Event Listeners for Chat
    sendBtn.addEventListener('click', sendMessage);

    messageInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });

    // Global function for quick actions (called from HTML)
    window.quickAction = async function (text) {
        addMessage(text, true);
        const loadingId = addLoading();

        try {
            const response = await fetch('/api/ask', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ question: text })
            });

            const data = await response.json();
            removeLoading(loadingId);

            if (data.success) {
                addMessage(data.response);
            } else {
                addMessage(`❌ Error: ${data.error}`);
            }
        } catch (error) {
            removeLoading(loadingId);
            addMessage(`❌ Network Error: ${error.message}`);
        }
    };
});
