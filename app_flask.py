from flask import Flask, request, jsonify, send_file, render_template, session, redirect, url_for, flash
from flask_cors import CORS
import os
import time
import re
import tempfile
import base64
from typing import Any
import requests
from dotenv import load_dotenv, find_dotenv
from transformers import pipeline
from PIL import Image
from gtts import gTTS
import io
import hashlib
import sqlite3
from datetime import datetime, timedelta

# Load environment variables
load_dotenv(find_dotenv())
HUGGINGFACE_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "your-secret-key-change-this")

# Cookie/session hardening suitable for HTTPS deployments
app.config.setdefault('SESSION_COOKIE_HTTPONLY', True)
app.config.setdefault('SESSION_COOKIE_SAMESITE', 'Lax')
app.config.setdefault('SESSION_COOKIE_SECURE', True)  # sent only over HTTPS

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
    """Decorator to require login; for API routes return 401 JSON instead of HTML redirect."""
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            # For API endpoints, return JSON 401 so fetch() can handle it
            if request.path.startswith('/api/'):
                return jsonify({'success': False, 'error': 'Unauthorized'}), 401
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    decorated_function.__name__ = f.__name__
    return decorated_function

# ========== Image to Text ==========
def clean_caption(caption: str) -> str:
    """
    Clean raw caption from BLIP so it's always safe and kid-friendly.
    """
    forbidden = ["kill", "suicide", "blood", "death", "fight", "gun", "weapon",
                 "violence", "sad", "lost", "parents", "bully", "anxiety", "depression",
                 "hate", "anger", "fear", "scary", "dark", "evil", "bad", "wrong",
                 "danger", "hurt", "pain", "cry", "tears", "lonely", "alone"]
    
    for word in forbidden:
        caption = re.sub(rf"\b{word}\b", "", caption, flags=re.IGNORECASE)

    if len(caption.split()) > 20:
        return "Two happy friends enjoying a bright day together"
    return caption.strip()

# ========== Kid-Friendly Story Filter ==========
def make_story_kid_friendly(story: str) -> str:
    """
    Cleans up any negative/adult content and ensures positivity.
    """
    replacements = {
        "bullied": "encouraged",
        "bully": "playfully teased",
        "depression": "a little worry",
        "anxiety": "butterflies in the stomach",
        "fight": "played a fun game",
        "evil": "mischievous but kind",
        "sorcerer": "friendly wizard",
        "sad": "thoughtful",
        "angry": "grumpy but then smiled",
        "judged": "noticed kindly",
        "scared": "excited",
        "afraid": "curious",
        "worried": "thoughtful",
        "upset": "surprised",
        "mad": "surprised",
        "hate": "love",
        "bad": "good",
        "wrong": "right",
        "dark": "bright",
        "night": "day",
        "storm": "rainbow",
        "thunder": "music",
        "lightning": "sparkles"
    }

    for bad, good in replacements.items():
        story = re.sub(rf"\b{bad}\b", good, story, flags=re.IGNORECASE)

    # Ensure story is positive and kid-friendly
    story = re.sub(r'\b(not|never|no|none|nothing)\b', 'always', story, flags=re.IGNORECASE)
    
    # Force positive closure
    if not story.endswith((".", "!", "?")):
        story += " And they all lived happily ever after."
    else:
        story += " And everyone laughed and smiled happily together."

    return story.strip()

# ========== Text Generation ==========
def generate_story_from_text(scenario: str) -> str:
    try:
        safe_scenario = clean_caption(scenario)

        story_generator = pipeline("text-generation", model="gpt2")

        prompt = (
            f"Create a gentle, positive, kid-safe story for children under 10 based on this image description:\n\n"
            f"{safe_scenario}\n\n"
            f"Requirements:\n"
            f"- Write exactly 3 short paragraphs.\n"
            f"- Paragraph 1: introduce the happy scene and friendly characters related to the description.\n"
            f"- Paragraph 2: include a simple, age-appropriate STEM fact or concept connected to the scene (e.g., nature, space, animals, simple physics, numbers, shapes, health, computers) and explain it in kid-friendly words.\n"
            f"- Paragraph 3: show a wholesome outcome or lesson that can help in school or everyday life, ending with a cozy closing.\n"
            f"Use only positive, age-appropriate words. Avoid scary, violent, or sad themes.\n"
            f"End with a peaceful bedtime closing such as 'sweet dreams', 'the stars watched over them', or 'they slept happily'.\n\n"
            f"Story:"
        )

        result = story_generator(
            prompt,
            max_new_tokens=240,
            temperature=0.7,
            top_p=0.9,
            do_sample=True,
            repetition_penalty=2.0,
            pad_token_id=50256
        )

        if result and "generated_text" in result[0]:
            raw_story = result[0]["generated_text"]

            # Remove prompt
            story = raw_story.replace(prompt, "").strip()

            # Remove loops like "Story:"
            story = re.sub(r"(Story:\s*)+", "", story)

            # Soft cleanup of unwanted chatter
            story = re.sub(r"(This was my favorite.*|please.*|thank.*|author.*)", "", story, flags=re.IGNORECASE)

            # Ensure gentle closure if missing
            if not re.search(r"(sweet dreams|stars|peacefully|happily)", story, re.IGNORECASE):
                story += " The stars twinkled above as everyone rested peacefully."

            # Clean, filter, and enforce 3 paragraphs
            story = make_story_kid_friendly(story.strip())
            sentences = re.split(r'(?<=[.!?])\s+', story)
            sentences = [s.strip() for s in sentences if s.strip()]

            # Split sentences into 3 roughly equal paragraphs
            if len(sentences) >= 6:
                third = max(2, len(sentences) // 3)
                para1 = " ".join(sentences[:third])
                para2 = " ".join(sentences[third:2*third])
                para3 = " ".join(sentences[2*third:])
                story = f"{para1}\n\n{para2}\n\n{para3}"
            elif len(sentences) >= 3:
                para1 = " ".join(sentences[:1])
                para2 = " ".join(sentences[1:2])
                para3 = " ".join(sentences[2:])
                story = f"{para1}\n\n{para2}\n\n{para3}"
            else:
                # Ensure at least 3 short paragraphs by duplicating if needed
                base = " ".join(sentences) if sentences else "A happy day with friends."
                story = f"{base}\n\n{base}\n\n{base}"

            return story
        else:
            return "No story generated."
    except Exception as e:
        print(f"❌ Exception during story generation: {e}")
        return "An error occurred while generating the story."

# ========== Text to Speech ==========
def generate_speech_from_text(text: str) -> bytes:
    """
    Convert story text to speech and return audio bytes.
    """
    try:
        tts = gTTS(text=text, lang='en', slow=False)
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        return audio_buffer.getvalue()
    except Exception as e:
        print(f"❌ Exception during audio generation: {e}")
        return None

# ========== Title Generation ==========
def generate_title(scenario: str, story: str) -> str:
    """Generate a short, cheerful, single-line title from scenario/story."""
    try:
        # Prefer a few key cheerful words from scenario
        base = scenario.strip()
        base = re.sub(r"[^A-Za-z0-9\s]", "", base)
        words = base.split()
        if len(words) >= 2:
            title = " ".join(words[:6])
        else:
            # Fallback: first sentence of story
            first_sentence = re.split(r'(?<=[.!?])\s+', story.strip())[0]
            title = re.sub(r"[^A-Za-z0-9\s]", "", first_sentence)
        # Ensure title is concise and title-cased
        title = title[:60].strip()
        title = title if title else "A Happy Little Adventure"
        return title.title()
    except Exception:
        return "A Happy Little Adventure"

_captioner = None

def _get_image_captioner():
    """Lazily initialize a lightweight image captioning pipeline (BLIP base)."""
    global _captioner
    if _captioner is None:
        try:
            _captioner = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")
        except Exception as e:
            print(f"Failed to load captioning model, falling back to placeholder. Error: {e}")
            _captioner = None
    return _captioner

# ========== Image Captioning ==========
def generate_text_from_image(image_data) -> str:
    """
    Generate text description from image using PIL and BLIP (if available).
    """
    try:
        # Convert base64 to PIL Image
        if isinstance(image_data, str):
            # Remove data:image/jpeg;base64, prefix if present
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes))
        else:
            image = Image.open(image_data)

        captioner = _get_image_captioner()
        if captioner is not None:
            try:
                captions = captioner(image)
                if isinstance(captions, list) and len(captions) > 0 and 'generated_text' in captions[0]:
                    raw_caption = captions[0]['generated_text']
                    cleaned = clean_caption(raw_caption)
                    return cleaned or "A bright and cheerful scene that kids would love"
            except Exception as ce:
                print(f"Captioning error, using fallback. Error: {ce}")

        # Fallback caption
        return "A cheerful student sharing knowledge with friends in a sunny classroom."
    except Exception as e:
        print(f"Error processing image: {e}")
        return "A happy, positive scene with friendly faces and bright colors."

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
        
        # Generate scenario from image
        scenario = generate_text_from_image(image_data)
        
        # Generate story from scenario (3 paragraphs)
        story = generate_story_from_text(scenario)
        
        # Generate a 1-line title
        title = generate_title(scenario, story)
        
        # Generate audio from story
        audio_data = generate_speech_from_text(story)
        
        if audio_data:
            # Convert audio to base64 for frontend
            audio_base64 = base64.b64encode(audio_data).decode('utf-8')
            
            return jsonify({
                'success': True,
                'title': title,
                'scenario': scenario,
                'story': story,
                'audio': audio_base64
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Failed to generate audio'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/health')
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Image-to-Story API is running'})

if __name__ == '__main__':
    if not HUGGINGFACE_API_TOKEN:
        print("Warning: HUGGINGFACE_API_TOKEN not found in environment variables")

    # Read PORT/DEBUG from environment for deployment platforms (Render/Heroku/Railway)
    port = int(os.environ.get('PORT', '5000'))
    debug_env = os.environ.get('FLASK_DEBUG', '1')
    debug = debug_env == '1' or debug_env.lower() == 'true'

    app.run(host='0.0.0.0', port=port, debug=debug)
