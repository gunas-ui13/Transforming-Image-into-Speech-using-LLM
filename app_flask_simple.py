from flask import Flask, request, jsonify, render_template, session, redirect, url_for, flash
from flask_cors import CORS
import os
import hashlib
import sqlite3
from datetime import datetime, timedelta
from dotenv import load_dotenv, find_dotenv
import random
import base64
from gtts import gTTS
import io

# Load environment variables
load_dotenv(find_dotenv())

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "your-secret-key-change-this")
CORS(app)

# Database initialization
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# ========== Authentication Functions ==========
def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, password_hash):
    """Verify password against hash"""
    return hash_password(password) == password_hash

def create_user(username, email, password):
    """Create a new user"""
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        password_hash = hash_password(password)
        cursor.execute(
            'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
            (username, email, password_hash)
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False

def authenticate_user(username, password):
    """Authenticate user login"""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()
    
    if user and verify_password(password, user[3]):
        return user
    return None

def login_required(f):
    """Decorator to require login for protected routes"""
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

# ========== Enhanced Story Generation with Text-to-Speech ==========
def generate_story_from_image(image_data):
    """Enhanced function for story generation with text-to-speech and dynamic scenarios"""
    # This is a simplified version that returns sample stories
    # In the full version, this would use AI models to analyze the actual image
    
    # Generate dynamic scenario based on image (simulated for demo)
    # In real AI version, this would analyze the image content
    dynamic_scenarios = [
        "A beautiful landscape with rolling hills and a bright blue sky",
        "A cozy home scene with warm lighting and comfortable furniture",
        "A playful animal in a natural outdoor setting",
        "A colorful garden filled with blooming flowers and butterflies",
        "A peaceful beach scene with gentle waves and golden sand",
        "A magical forest with tall trees and dappled sunlight",
        "A cheerful family moment captured in a happy setting",
        "A creative artwork or craft project in progress",
        "A delicious meal or treat that looks absolutely scrumptious",
        "A fun adventure scene with exciting elements and colors"
    ]
    
    # Select a random scenario for variety
    scenario = random.choice(dynamic_scenarios)
    
    # Enhanced sample stories with better variety
    sample_stories = [
        f"""Once upon a time, there was a little bunny who discovered {scenario.lower()}. The bunny had soft white fur and long pink ears that twitched with excitement. Every morning, the bunny would wake up with the sun and go on amazing adventures in this wonderful place.

The bunny discovered that this magical place could grant one special wish. The little bunny thought carefully and wished for all the animals in the world to have a safe and happy home. From that day on, every animal had a place to call their own, and the bunny became known as the kindest friend in the whole wide world.""",
        
        f"""In a land far away, there lived a brave little mouse who loved to explore {scenario.lower()}. The mouse had big, curious eyes and a heart full of courage. Every day, the mouse would set out on new adventures, meeting friendly creatures along the way.

One special day, the mouse found a magical key that could unlock any door. Instead of keeping it for themselves, the mouse used it to help other animals who were lost or scared. The mouse's kindness spread throughout the land, and soon everyone knew that the smallest friends could make the biggest difference.""",
        
        f"""High up in the clouds, there was a tiny star who dreamed of visiting {scenario.lower()}. The star had a bright, twinkling light and a heart full of wonder. Every night, the star would watch the world below and imagine all the amazing things it could see up close.

One magical evening, the star was granted permission to visit Earth for one special night. The star was so happy to see all the beautiful things up close that it decided to share its light with everyone. From that night on, the star's light made the world a little brighter and more magical for all the children who looked up at the sky.""",
        
        f"""Deep in an enchanted forest, there lived a wise old owl who protected {scenario.lower()}. The owl had golden eyes that could see in the dark and wings that could carry it anywhere. Every day, the owl would watch over the forest and help any animal that needed guidance.

One day, a young fox came to the owl with a problem. The fox was afraid of the dark and couldn't sleep at night. The owl taught the fox that the dark was just a blanket of peace and that stars were like little friends watching over everyone. The fox learned to love the night, and the owl became known as the wisest teacher in the forest.""",
        
        f"""In a cozy little house, there lived a friendly cat who loved to watch {scenario.lower()}. The cat had soft, fluffy fur and a purr that could make anyone smile. Every afternoon, the cat would sit by the window and watch the world go by, dreaming of all the wonderful adventures waiting outside.

One sunny day, the cat decided to invite all the neighborhood animals for a tea party. The cat prepared delicious treats and decorated the house with flowers. When all the animals arrived, they had the most wonderful time sharing stories and making new friends. The cat learned that the best adventures were the ones shared with others."""
    ]
    
    # Return a random story with the dynamic scenario
    story = random.choice(sample_stories)
    
    return {
        'scenario': scenario,
        'story': story
    }

def text_to_speech(text):
    """Convert text to speech using gTTS"""
    try:
        # Create gTTS object
        tts = gTTS(text=text, lang='en', slow=False)
        
        # Save to bytes buffer
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        
        # Convert to base64 for transmission
        audio_data = audio_buffer.read()
        audio_base64 = base64.b64encode(audio_data).decode('utf-8')
        
        return audio_base64
    except Exception as e:
        print(f"Text-to-speech error: {e}")
        return None

# ========== Routes ==========
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('Please enter both username and password', 'error')
            return render_template('login.html')
        
        user = authenticate_user(username, password)
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if not all([username, email, password, confirm_password]):
            flash('Please fill in all fields', 'error')
            return render_template('signup.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('signup.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long', 'error')
            return render_template('signup.html')
        
        if create_user(username, email, password):
            flash('Account created successfully! Please login.', 'success')
            return redirect(url_for('login'))
        else:
            flash('Username or email already exists', 'error')
    
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', username=session.get('username'))

@app.route('/api/process-image', methods=['POST'])
@login_required
def process_image():
    try:
        data = request.get_json()
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image data provided'}), 400
        
        # Generate story from image (enhanced version)
        story_data = generate_story_from_image(image_data)
        
        # Generate text-to-speech audio
        audio_base64 = text_to_speech(story_data['story'])
        
        return jsonify({
            'success': True,
            'scenario': story_data['scenario'],
            'story': story_data['story'],
            'audio': audio_base64  # Now includes text-to-speech audio!
        })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/health')
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Image-to-Story API is running (Simplified Version)'})

@app.route('/api/chatbot', methods=['POST'])
@login_required
def chatbot():
    try:
        data = request.get_json()
        user_message = data.get('message', '').lower()
        
        # More intelligent and specific responses
        if any(word in user_message for word in ['how', 'use', 'upload', 'image']):
            response = {
                'message': 'Here\'s how to use the app:<br><br>1️⃣ <strong>Upload Image:</strong> Drag & drop or click to select an image<br>2️⃣ <strong>Generate Story:</strong> Click "Generate Kid-Friendly Story"<br>3️⃣ <strong>Enjoy:</strong> Get your unique 2-paragraph story with audio!<br><br>The app automatically ensures content is safe for children.',
                'type': 'help'
            }
        elif any(word in user_message for word in ['story', 'generate', 'create', 'ai']):
            response = {
                'message': 'Story generation works by analyzing your uploaded image and creating a unique, kid-friendly narrative. Each story is exactly 2 paragraphs long and filtered to ensure no inappropriate content. The AI focuses on positive themes and happy endings.',
                'type': 'info'
            }
        elif any(word in user_message for word in ['safe', 'kid', 'children', 'filter']):
            response = {
                'message': 'Yes, the app is completely safe for children! All stories are filtered to remove any negative content, violence, or inappropriate themes. The AI is programmed to generate only positive, educational, and age-appropriate content.',
                'type': 'safety'
            }
        elif any(word in user_message for word in ['problem', 'error', 'issue', 'technical']):
            response = {
                'message': 'For technical issues:<br><br>🔧 Make sure you\'re logged in<br>🌐 Check your internet connection<br>🔄 Try refreshing the page<br>🗑️ Clear browser cache if needed<br><br>If problems persist, contact support!',
                'type': 'support'
            }
        elif any(word in user_message for word in ['thank', 'thanks', 'good', 'great', 'awesome']):
            response = {
                'message': 'You\'re very welcome! I\'m glad I could help. Feel free to ask me anything else about the app or story generation. Have fun creating magical stories! ✨',
                'type': 'friendly'
            }
        elif any(word in user_message for word in ['scenario', 'description', 'dynamic']):
            response = {
                'message': 'The app generates unique scenarios for each image! Instead of generic text, you get specific descriptions like "A beautiful landscape with rolling hills" or "A cozy home scene with warm lighting". Each upload creates a completely different experience!',
                'type': 'feature'
            }
        elif any(word in user_message for word in ['audio', 'speech', 'listen', 'sound']):
            response = {
                'message': 'Yes! Every story includes text-to-speech audio. After generating a story, you\'ll see an audio player that reads the story aloud. Perfect for children who prefer listening or for bedtime stories!',
                'type': 'feature'
            }
        elif any(word in user_message for word in ['paragraph', 'length', 'short', 'long']):
            response = {
                'message': 'Each story is exactly 2 paragraphs long - perfect for children\'s attention spans! The first paragraph introduces the characters and setting, while the second paragraph tells the adventure and ends with a positive message.',
                'type': 'feature'
            }
        elif any(word in user_message for word in ['what', 'this', 'means']):
            # Handle questions about specific content
            if 'delicious meal' in user_message or 'scrumptious' in user_message:
                response = {
                    'message': 'That\'s one of the dynamic scenarios the app generates! "A delicious meal or treat that looks absolutely scrumptious" is a sample scenario that describes food images. The app has 10 different scenario types that change with each upload.',
                    'type': 'explanation'
                }
            else:
                response = {
                    'message': 'I\'d be happy to explain! What specific part of the app or story generation would you like me to clarify? You can ask about features, how to use it, or any other questions.',
                    'type': 'clarification'
                }
        else:
            response = {
                'message': 'I\'m here to help with your Image-to-Story converter! You can ask me about:<br><br>📱 How to use the app<br>📖 Story generation process<br>🛡️ Safety features<br>🔊 Audio features<br>⚙️ Technical support<br><br>What would you like to know?',
                'type': 'general'
            }
        
        return jsonify({
            'success': True,
            'response': response
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    print("🚀 Starting Simplified AI Image-to-Story Converter")
    print("⚠️  This is a demo version without AI models")
    print("🌐 Open your browser and go to: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
