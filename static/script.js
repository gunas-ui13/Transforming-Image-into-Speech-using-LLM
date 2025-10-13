// Main JavaScript functionality for the Image-to-Story Converter

class ImageStoryConverter {
    constructor() {
        this.initializeElements();
        this.bindEvents();
        this.currentImageData = null;
        this.initializeChatbot();
    }

    initializeElements() {
        this.uploadArea = document.getElementById('uploadArea');
        this.fileInput = document.getElementById('fileInput');
        this.previewSection = document.getElementById('previewSection');
        this.imagePreview = document.getElementById('imagePreview');
        this.processBtn = document.getElementById('processBtn');
        this.loading = document.getElementById('loading');
        this.resultsSection = document.getElementById('resultsSection');
        this.scenarioText = document.getElementById('scenarioText');
        this.storyText = document.getElementById('storyText');
        this.storyTitle = document.getElementById('storyTitle');
        this.audioPlayer = document.getElementById('audioPlayer');
        
        // Chatbot elements
        this.chatbotWidget = document.getElementById('chatbotWidget');
        this.chatbotHeader = document.getElementById('chatbotHeader');
        this.chatbotToggle = document.getElementById('chatbotToggle');
        this.chatbotBody = document.getElementById('chatbotBody');
        this.chatbotMessages = document.getElementById('chatbotMessages');
        this.chatbotInput = document.getElementById('chatbotInput');
        this.chatbotSend = document.getElementById('chatbotSend');
    }

    initializeChatbot() {
        // Set initial state
        this.chatbotWidget.classList.add('collapsed');
        
        // Bind chatbot events
        this.chatbotHeader.addEventListener('click', () => this.toggleChatbot());
        this.chatbotSend.addEventListener('click', () => this.sendChatbotMessage());
        this.chatbotInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendChatbotMessage();
            }
        });
    }

    toggleChatbot() {
        this.chatbotWidget.classList.toggle('collapsed');
        if (!this.chatbotWidget.classList.contains('collapsed')) {
            this.chatbotInput.focus();
        }
    }

    async sendChatbotMessage() {
        const message = this.chatbotInput.value.trim();
        if (!message) return;

        // Add user message
        this.addChatbotMessage(message, 'user');
        this.chatbotInput.value = '';

        // Show typing indicator
        this.addTypingIndicator();

        // Get bot response
        const response = await this.getChatbotResponse(message);
        
        // Remove typing indicator and add bot response
        this.removeTypingIndicator();
        this.addChatbotMessage(response, 'bot');
    }

    addChatbotMessage(message, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.innerHTML = message;
        
        messageDiv.appendChild(contentDiv);
        this.chatbotMessages.appendChild(messageDiv);
        
        // Scroll to bottom
        this.chatbotMessages.scrollTop = this.chatbotMessages.scrollHeight;
    }

    addTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.className = 'message bot-message typing-indicator';
        typingDiv.id = 'typingIndicator';
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.innerHTML = '<em>AI Assistant is typing...</em>';
        
        typingDiv.appendChild(contentDiv);
        this.chatbotMessages.appendChild(typingDiv);
        this.chatbotMessages.scrollTop = this.chatbotMessages.scrollHeight;
    }

    removeTypingIndicator() {
        const typingIndicator = document.getElementById('typingIndicator');
        if (typingIndicator) {
            typingIndicator.remove();
        }
    }

    async getChatbotResponse(userMessage) {
        try {
            // Try to get response from backend API first
            const response = await fetch('/api/chatbot', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: userMessage
                })
            });

            if (response.ok) {
                const data = await response.json();
                if (data.success) {
                    return data.response.message; // Return just the message without prefix
                }
            }
        } catch (error) {
            console.log('Backend chatbot unavailable, using local responses');
        }

        // Fallback to local responses if backend is unavailable
        const lowerMessage = userMessage.toLowerCase();
        
        // Help with app usage
        if (lowerMessage.includes('how to use') || lowerMessage.includes('how do i')) {
            return `Here's how to use the app:<br><br>
            <strong>1. Upload Image:</strong> Drag & drop or click to select an image<br>
            <strong>2. Generate Story:</strong> Click "Generate Kid-Friendly Story"<br>
            <strong>3. Read & Enjoy:</strong> Get your 2-paragraph story!<br><br>
            The app automatically filters content to ensure stories are safe for children.`;
        }
        
        // Story generation questions
        if (lowerMessage.includes('story') && (lowerMessage.includes('generate') || lowerMessage.includes('create'))) {
            return `Story generation works like this:<br><br>
            • Upload any image (JPG, PNG, GIF, WebP)<br>
            • AI analyzes the image content<br>
            • Generates a 2-paragraph kid-friendly story<br>
            • Content is filtered for safety<br>
            • Stories are positive and educational`;
        }
        
        // Technical questions
        if (lowerMessage.includes('technical') || lowerMessage.includes('problem') || lowerMessage.includes('error')) {
            return `For technical support:<br><br>
            • Make sure you're logged in<br>
            • Check your internet connection<br>
            • Try refreshing the page<br>
            • Clear browser cache if needed<br>
            • Contact support if issues persist`;
        }
        
        // General help
        if (lowerMessage.includes('help') || lowerMessage.includes('support')) {
            return `I'm here to help! You can ask me about:<br><br>
            • How to use the app<br>
            • Story generation process<br>
            • Technical issues<br>
            • Content safety features<br>
            • Any other questions!`;
        }
        
        // Default response
        return `I'm here to help you with the Image-to-Story converter! You can ask me about how to use the app, story generation, technical support, or anything else you need help with. What would you like to know more about?`;
    }

    bindEvents() {
        // Drag and drop events
        this.uploadArea.addEventListener('dragover', this.handleDragOver.bind(this));
        this.uploadArea.addEventListener('dragleave', this.handleDragLeave.bind(this));
        this.uploadArea.addEventListener('drop', this.handleDrop.bind(this));
        
        // Click events
        this.uploadArea.addEventListener('click', () => this.fileInput.click());
        this.fileInput.addEventListener('change', this.handleFileSelect.bind(this));
        this.processBtn.addEventListener('click', this.processImage.bind(this));
    }

    handleDragOver(e) {
        e.preventDefault();
        this.uploadArea.classList.add('dragover');
    }

    handleDragLeave() {
        this.uploadArea.classList.remove('dragover');
    }

    handleDrop(e) {
        e.preventDefault();
        this.uploadArea.classList.remove('dragover');
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            this.handleFile(files[0]);
        }
    }

    handleFileSelect(e) {
        if (e.target.files.length > 0) {
            this.handleFile(e.target.files[0]);
        }
    }

    handleFile(file) {
        if (!file.type.startsWith('image/')) {
            this.showMessage('Please select an image file', 'error');
            return;
        }

        const reader = new FileReader();
        reader.onload = (e) => {
            this.currentImageData = e.target.result;
            this.imagePreview.src = this.currentImageData;
            this.previewSection.style.display = 'block';
            this.resultsSection.style.display = 'none';
            this.showMessage('Image uploaded successfully!', 'success');
        };
        reader.readAsDataURL(file);
    }

    async processImage() {
        if (!this.currentImageData) {
            this.showMessage('Please upload an image first', 'error');
            return;
        }

        // Show loading state
        this.setLoadingState(true);

        try {
            const response = await fetch('/api/process-image', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                credentials: 'include',
                body: JSON.stringify({
                    image: this.currentImageData
                })
            });

            // Detect auth redirects or non-JSON responses (e.g., redirected to login)
            if (response.redirected || response.status === 401 || response.status === 403 || response.status === 302) {
                this.showMessage('Your session expired. Please log in to continue.', 'error');
                // Redirect to login page if available
                setTimeout(() => {
                    window.location.href = response.url && response.redirected ? response.url : '/login';
                }, 800);
                return;
            }

            const contentType = response.headers.get('content-type') || '';
            if (!contentType.includes('application/json')) {
                this.showMessage('Unexpected server response. Please log in and try again.', 'error');
                return;
            }

            const data = await response.json();

            if (data && data.success) {
                this.displayResults(data);
                this.showMessage('Story generated successfully!', 'success');
            } else {
                this.showMessage((data && data.error) || 'Failed to process image', 'error');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showMessage('Network error. Please try again.', 'error');
        } finally {
            this.setLoadingState(false);
        }
    }

    displayResults(data) {
        // Display scenario and story text
        this.scenarioText.textContent = data.scenario;
        // Set title if present
        if (data.title && this.storyTitle) {
            this.storyTitle.textContent = data.title;
        }
        // Ensure 3-paragraph formatting in UI
        if (typeof data.story === 'string') {
            const parts = data.story.split(/\n\n+/).map(p => p.trim()).filter(Boolean);
            if (parts.length >= 3) {
                this.storyText.innerHTML = parts.map(p => `<p class="story-text">${p}</p>`).join('');
            } else {
                this.storyText.textContent = data.story;
            }
        } else {
            this.storyText.textContent = '';
        }
        
        // Handle audio if available
        if (data.audio) {
            try {
                // Convert base64 to audio blob
                const audioBlob = new Blob([
                    Uint8Array.from(atob(data.audio), c => c.charCodeAt(0))
                ], { type: 'audio/mp3' });
                
                const audioUrl = URL.createObjectURL(audioBlob);
                this.audioPlayer.src = audioUrl;
                this.audioPlayer.style.display = 'block';
                
                // Add play button for better user experience
                this.addPlayButton();
                
            } catch (error) {
                console.log('Audio processing error:', error);
                this.audioPlayer.style.display = 'none';
            }
        } else {
            // Hide audio player if no audio
            this.audioPlayer.style.display = 'none';
        }
        
        // Show success message
        this.showMessage('Story generated successfully! You can now read and listen to it!', 'success');
    }

    addPlayButton() {
        // Remove existing play button if any
        const existingButton = document.querySelector('.play-audio-btn');
        if (existingButton) {
            existingButton.remove();
        }
        
        // Create play button
        const playButton = document.createElement('button');
        playButton.className = 'play-audio-btn';
        playButton.innerHTML = '🔊 Play Story Audio';
        playButton.style.cssText = `
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 1rem;
            margin: 15px 0;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        `;
        
        // Add hover effect
        playButton.addEventListener('mouseenter', () => {
            playButton.style.transform = 'translateY(-2px)';
            playButton.style.boxShadow = '0 6px 20px rgba(0,0,0,0.3)';
        });
        
        playButton.addEventListener('mouseleave', () => {
            playButton.style.transform = 'translateY(0)';
            playButton.style.boxShadow = '0 4px 15px rgba(0,0,0,0.2)';
        });
        
        // Add click functionality
        playButton.addEventListener('click', () => {
            if (this.audioPlayer.paused) {
                this.audioPlayer.play();
                playButton.innerHTML = '⏸️ Pause Audio';
            } else {
                this.audioPlayer.pause();
                playButton.innerHTML = '🔊 Play Story Audio';
            }
        });
        
        // Insert play button before audio player
        this.audioPlayer.parentNode.insertBefore(playButton, this.audioPlayer);
        
        // Update button text when audio ends
        this.audioPlayer.addEventListener('ended', () => {
            playButton.innerHTML = '🔊 Play Story Audio';
        });
    }

    setLoadingState(isLoading) {
        this.loading.style.display = isLoading ? 'block' : 'none';
        this.processBtn.disabled = isLoading;
    }

    showMessage(message, type = 'info') {
        // Remove existing messages
        const existingMessage = document.querySelector(`.${type}-message`);
        if (existingMessage) {
            existingMessage.remove();
        }

        const messageDiv = document.createElement('div');
        messageDiv.className = `${type}-message`;
        messageDiv.textContent = message;
        
        // Add icon based on message type
        const icon = type === 'error' ? '❌' : type === 'success' ? '✅' : 'ℹ️';
        messageDiv.innerHTML = `${icon} ${message}`;
        
        this.previewSection.appendChild(messageDiv);
        
        // Auto-remove after 5 seconds
        setTimeout(() => {
            if (messageDiv.parentNode) {
                messageDiv.remove();
            }
        }, 5000);
    }

    // Utility method to check API health
    async checkApiHealth() {
        try {
            const response = await fetch('/api/health');
            const data = await response.json();
            console.log('API Health:', data);
            return data.status === 'healthy';
        } catch (error) {
            console.error('API Health Check Failed:', error);
            return false;
        }
    }

    // Method to reset the form
    resetForm() {
        this.currentImageData = null;
        this.imagePreview.src = '';
        this.previewSection.style.display = 'none';
        this.resultsSection.style.display = 'none';
        this.fileInput.value = '';
        this.scenarioText.textContent = '';
        this.storyText.textContent = '';
        this.audioPlayer.src = '';
        
        // Remove any messages
        const messages = document.querySelectorAll('.error-message, .success-message');
        messages.forEach(msg => msg.remove());
    }
}

// Enhanced file validation
function validateImageFile(file) {
    const validTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif', 'image/webp'];
    const maxSize = 10 * 1024 * 1024; // 10MB

    if (!validTypes.includes(file.type)) {
        return { valid: false, message: 'Please select a valid image file (JPG, PNG, GIF, or WebP)' };
    }

    if (file.size > maxSize) {
        return { valid: false, message: 'File size must be less than 10MB' };
    }

    return { valid: true };
}

// Enhanced error handling
function handleGlobalError(error) {
    console.error('Global Error:', error);
    
    // Show user-friendly error message
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error-message';
    errorDiv.innerHTML = '❌ An unexpected error occurred. Please refresh the page and try again.';
    
    document.body.appendChild(errorDiv);
    
    // Remove after 10 seconds
    setTimeout(() => {
        if (errorDiv.parentNode) {
            errorDiv.remove();
        }
    }, 10000);
}

// Initialize the application when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    try {
        // Initialize the main application
        window.imageStoryConverter = new ImageStoryConverter();
        
        // Check API health on startup
        setTimeout(() => {
            window.imageStoryConverter.checkApiHealth();
        }, 1000);
        
        // Add global error handler
        window.addEventListener('error', handleGlobalError);
        window.addEventListener('unhandledrejection', (event) => {
            handleGlobalError(event.reason);
        });
        
        console.log('Image-to-Story Converter initialized successfully!');
        
    } catch (error) {
        console.error('Failed to initialize application:', error);
        handleGlobalError(error);
    }
});

// Add keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter to process image
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        if (window.imageStoryConverter && window.imageStoryConverter.currentImageData) {
            window.imageStoryConverter.processImage();
        }
    }
    
    // Escape to reset form
    if (e.key === 'Escape') {
        if (window.imageStoryConverter) {
            window.imageStoryConverter.resetForm();
        }
    }
});
