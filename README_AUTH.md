# 🔐 AI Image-to-Story Converter - Authenticated Web Application

A secure, full-stack web application with user authentication that transforms images into magical, kid-friendly stories using AI. Built with Flask backend, SQLite database, and modern HTML/CSS/JavaScript frontend.

## ✨ Features

- **🔐 User Authentication**: Secure login/signup system with password hashing
- **🛡️ Protected Routes**: Image processing only available to authenticated users
- **👶 Kid-Friendly Content**: Strict filtering ensures no adult content in stories
- **📝 2-Paragraph Stories**: AI generates exactly 2 paragraphs for consistent storytelling
- **🎵 Text-to-Speech**: Converts generated stories into audio narration
- **📱 Responsive Design**: Works perfectly on all devices
- **🎨 Modern UI**: Beautiful gradients, animations, and intuitive interface
- **📊 User Dashboard**: Personalized experience with stats and welcome messages

## 🏗️ Architecture

```
├── Authentication System
│   ├── User registration and login
│   ├── Password hashing (SHA-256)
│   ├── Session management
│   └── Protected route decorators
├── Backend (Flask API)
│   ├── User management endpoints
│   ├── Image processing with AI
│   ├── Story generation (strictly kid-friendly)
│   └── Text-to-speech conversion
├── Frontend (HTML/CSS/JS)
│   ├── Login/Signup pages
│   ├── User dashboard
│   ├── Image upload interface
│   └── Story display and audio
└── Database (SQLite)
    └── User accounts and credentials
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Hugging Face API token
- Secret key for session management

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd phase2
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements_flask.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   HUGGINGFACE_API_TOKEN=your_huggingface_token_here
   SECRET_KEY=your_secret_key_here_change_this
   ```

5. **Run the application**
   ```bash
   python start_app.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:5000`

## 📁 Project Structure

```
phase2/
├── app_flask.py              # Main Flask application with auth
├── templates/
│   ├── login.html           # User login page
│   ├── signup.html          # User registration page
│   └── dashboard.html       # Main user dashboard
├── static/
│   ├── style.css            # CSS styles
│   └── script.js            # JavaScript functionality
├── requirements_flask.txt    # Python dependencies
├── start_app.py             # Simple startup script
├── README_AUTH.md           # This file
└── .env                     # Environment variables (create this)
```

## 🔐 Authentication Flow

1. **First Visit**: Users are redirected to `/login`
2. **New Users**: Can create account via `/signup`
3. **Login**: Authenticated users access `/dashboard`
4. **Protected Routes**: All AI functionality requires authentication
5. **Logout**: Users can safely log out and clear sessions

## 🎯 User Experience

### 1. **Login/Signup**
- Clean, modern authentication forms
- Real-time password validation
- Flash messages for feedback
- Responsive design for all devices

### 2. **Dashboard**
- Personalized welcome message
- Statistics overview
- Quick access to story creation
- Navigation with logout option

### 3. **Story Creation**
- Drag-and-drop image upload
- Real-time processing feedback
- Kid-friendly story generation
- Audio narration output

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `HUGGINGFACE_API_TOKEN` | Your Hugging Face API token | Yes |
| `SECRET_KEY` | Secret key for session encryption | Yes |

### API Endpoints

- `GET /` - Redirects to login or dashboard
- `GET /login` - Login page
- `POST /login` - User authentication
- `GET /signup` - Registration page
- `POST /signup` - User creation
- `GET /dashboard` - User dashboard (protected)
- `POST /api/process-image` - Process image (protected)
- `GET /logout` - User logout

## 🛡️ Security Features

- **Password Hashing**: SHA-256 encryption for all passwords
- **Session Management**: Secure Flask sessions with secret key
- **Route Protection**: Decorator-based authentication requirements
- **Input Validation**: Form validation and sanitization
- **SQL Injection Protection**: Parameterized database queries

## 👶 Kid-Friendly Content Filtering

The application includes multiple layers of content filtering:

### 1. **Forbidden Words List**
- Violence, weapons, negative emotions
- Adult content and inappropriate themes
- Scary or dark concepts

### 2. **Content Replacement**
- Negative words → Positive alternatives
- "sad" → "thoughtful"
- "dark" → "bright"
- "scary" → "exciting"

### 3. **Story Generation**
- AI prompts specifically designed for children
- Positive vocabulary requirements
- Happy endings enforced
- 2-paragraph structure maintained

## 🎨 Customization

### Styling
- Modify `static/style.css` for visual changes
- Update color schemes and gradients
- Add custom animations and effects

### Authentication
- Edit `app_flask.py` for auth logic changes
- Modify user validation rules
- Add additional user fields

### Story Generation
- Adjust content filtering rules
- Modify AI prompts for different story styles
- Change paragraph structure requirements

## 🚀 Deployment

### Local Development
```bash
python start_app.py
```

### Production Deployment
1. **Using Gunicorn**:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app_flask:app
   ```

2. **Environment Variables**:
   - Set `SECRET_KEY` to a strong, random string
   - Ensure `HUGGINGFACE_API_TOKEN` is valid
   - Disable debug mode in production

3. **Database**:
   - SQLite database is created automatically
   - For production, consider PostgreSQL or MySQL

## 🔍 Troubleshooting

### Common Issues

1. **Authentication Errors**
   - Check `.env` file exists and contains valid tokens
   - Verify `SECRET_KEY` is set
   - Clear browser cookies if sessions are stuck

2. **Database Issues**
   - Ensure write permissions in project directory
   - Check if `users.db` file is created
   - Restart application if database is corrupted

3. **Story Generation Problems**
   - Verify Hugging Face API token is valid
   - Check internet connection for model downloads
   - First run may take time to download AI models

### Debug Mode
Enable debug mode for development:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## 📱 Mobile Support

- **Responsive Design**: Works on all screen sizes
- **Touch-Friendly**: Optimized for mobile devices
- **Progressive Web App**: Can be installed on mobile devices
- **Cross-Platform**: Works on iOS, Android, and desktop

## 🔮 Future Enhancements

- **User Profiles**: Customizable user settings
- **Story History**: Save and retrieve previous stories
- **Multiple Languages**: Support for different languages
- **Advanced AI Models**: Integration with more sophisticated models
- **Social Features**: Share stories with other users
- **Premium Features**: Advanced story customization options

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Flask** for the web framework and authentication
- **Hugging Face** for AI models and transformers
- **gTTS** for text-to-speech functionality
- **SQLite** for lightweight database management

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the authentication documentation

---

**Happy Storytelling with Security! 🔐✨👶**

