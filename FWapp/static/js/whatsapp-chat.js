// WhatsApp Chat Integration
document.addEventListener('DOMContentLoaded', function () {
    const chatButton = document.getElementById('whatsappChatButton');
    const chatModal = document.getElementById('whatsappChatModal');
    const closeButton = document.getElementById('closeWhatsAppChat');
    const messageInput = document.getElementById('whatsappMessageInput');
    const sendButton = document.getElementById('whatsappSendButton');
    const messagesContainer = document.getElementById('whatsappChatMessages');
    const unreadBadge = document.getElementById('unreadBadge');

    let unreadCount = 0;
    let sessionId = getSessionId();

    // Initialize session ID if not exists
    function getSessionId() {
        let sessionId = sessionStorage.getItem('whatsapp_session_id');
        if (!sessionId) {
            sessionId = 'session_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
            sessionStorage.setItem('whatsapp_session_id', sessionId);
        }
        return sessionId;
    }

    // Toggle chat modal
    chatButton.addEventListener('click', function () {
        chatModal.classList.toggle('active');
        if (chatModal.classList.contains('active')) {
            unreadCount = 0;
            updateUnreadBadge();
            loadChatHistory();
        }
    });

    closeButton.addEventListener('click', function () {
        chatModal.classList.remove('active');
    });

    // Close on outside click
    chatModal.addEventListener('click', function (e) {
        if (e.target === chatModal) {
            chatModal.classList.remove('active');
        }
    });

    // Send message
    function sendMessage() {
        const messageText = messageInput.value.trim();
        if (!messageText) return;

        // Display sent message
        addMessage(messageText, 'sent');
        messageInput.value = '';

        // Send to backend
        fetch('/whatsapp/send-message/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCsrfToken()
            },
            body: JSON.stringify({
                message: messageText,
                session_id: sessionId,
                phone_number: '+919618394701'
            })
        })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    console.log('Message sent successfully');
                } else {
                    console.error('Error sending message:', data.error);
                    showError('Failed to send message. Please try again.');
                }
            })
            .catch(error => {
                console.error('Error:', error);
                showError('Network error. Please check your connection.');
            });
    }

    // Send button click
    sendButton.addEventListener('click', sendMessage);

    // Enter key to send
    messageInput.addEventListener('keypress', function (e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    // Add message to chat
    function addMessage(text, type, timestamp = null) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `whatsapp-message ${type}`;

        const bubble = document.createElement('div');
        bubble.className = `message-bubble ${type}`;

        const textDiv = document.createElement('div');
        textDiv.className = 'message-text';
        textDiv.textContent = text;

        const timeDiv = document.createElement('div');
        timeDiv.className = 'message-time';
        timeDiv.textContent = timestamp || getCurrentTime();

        bubble.appendChild(textDiv);
        bubble.appendChild(timeDiv);
        messageDiv.appendChild(bubble);

        messagesContainer.appendChild(messageDiv);
        scrollToBottom();
    }

    // Get current time
    function getCurrentTime() {
        const now = new Date();
        return now.toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit',
            hour12: true
        });
    }

    // Scroll to bottom
    function scrollToBottom() {
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    // Load chat history
    function loadChatHistory() {
        fetch(`/whatsapp/chat-history/?session_id=${sessionId}`)
            .then(response => response.json())
            .then(data => {
                if (data.success && data.messages) {
                    // Clear welcome message if there are messages
                    const welcomeMsg = messagesContainer.querySelector('.whatsapp-welcome-msg');
                    if (data.messages.length > 0 && welcomeMsg) {
                        welcomeMsg.remove();
                    }

                    // Add messages
                    data.messages.forEach(msg => {
                        addMessage(msg.text, msg.type, msg.timestamp);
                    });
                }
            })
            .catch(error => {
                console.error('Error loading chat history:', error);
            });
    }

    // Update unread badge
    function updateUnreadBadge() {
        if (unreadCount > 0) {
            unreadBadge.textContent = unreadCount > 9 ? '9+' : unreadCount;
            unreadBadge.style.display = 'flex';
        } else {
            unreadBadge.style.display = 'none';
        }
    }

    // Show error message
    function showError(message) {
        const errorDiv = document.createElement('div');
        errorDiv.className = 'whatsapp-message received';
        errorDiv.innerHTML = `
            <div class="message-bubble received" style="background: #FFE5E5; color: #D32F2F;">
                <div class="message-text">${message}</div>
            </div>
        `;
        messagesContainer.appendChild(errorDiv);
        scrollToBottom();
    }

    // Get CSRF token
    function getCsrfToken() {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            const [name, value] = cookie.trim().split('=');
            if (name === 'csrftoken') {
                return value;
            }
        }
        return '';
    }

    // Poll for new messages (simulate real-time)
    setInterval(function () {
        if (chatModal.classList.contains('active')) {
            checkForNewMessages();
        }
    }, 3000); // Check every 3 seconds

    function checkForNewMessages() {
        fetch(`/whatsapp/check-messages/?session_id=${sessionId}`)
            .then(response => response.json())
            .then(data => {
                if (data.success && data.new_messages) {
                    data.new_messages.forEach(msg => {
                        addMessage(msg.text, 'received', msg.timestamp);
                    });
                }
            })
            .catch(error => {
                console.error('Error checking messages:', error);
            });
    }

    // Check for new messages when modal is closed
    setInterval(function () {
        if (!chatModal.classList.contains('active')) {
            fetch(`/whatsapp/check-messages/?session_id=${sessionId}`)
                .then(response => response.json())
                .then(data => {
                    if (data.success && data.new_messages && data.new_messages.length > 0) {
                        unreadCount += data.new_messages.length;
                        updateUnreadBadge();
                    }
                })
                .catch(error => {
                    console.error('Error checking messages:', error);
                });
        }
    }, 5000); // Check every 5 seconds when closed
});
