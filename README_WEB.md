# 🖼️ AI Image-to-Story Converter - Web Application

A modern, full-stack web application that transforms images into magical stories using AI. Built with Flask backend and modern HTML/CSS/JavaScript frontend.

## ✨ Features

- **Modern Web Interface**: Beautiful, responsive design with drag-and-drop functionality
- **AI-Powered Story Generation**: Uses Hugging Face models and GPT for story creation
- **Text-to-Speech**: Converts generated stories into audio narration
- **Real-time Processing**: Live feedback and progress indicators
- **Mobile Responsive**: Works perfectly on all devices
- **Drag & Drop**: Easy image upload with visual feedback
- **Audio Playback**: Built-in audio player for generated stories

## 🏗️ Architecture

```
├── Backend (Flask API)
│   ├── Image processing
│   ├── AI story generation
│   ├── Text-to-speech conversion
│   └── RESTful API endpoints
├── Frontend (HTML/CSS/JS)
│   ├── Modern UI components
│   ├── Drag & drop interface
│   ├── Real-time updates
│   └── Responsive design
└── AI Models
    ├── Image captioning
    ├── Story generation
    └── Speech synthesis
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Hugging Face API token
- OpenAI API key (optional, for enhanced story generation)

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
   OPENAI_API_KEY=your_openai_key_here
   ```

5. **Run the application**
   ```bash
   python app_flask.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:5000`

## 📁 Project Structure

```
phase2/
├── app_flask.py              # Flask backend server
├── templates/
│   └── index.html           # Main HTML template
├── static/
│   ├── style.css            # CSS styles
│   └── script.js            # JavaScript functionality
├── requirements_flask.txt    # Python dependencies
├── README_WEB.md            # This file
└── .env                     # Environment variables (create this)
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `HUGGINGFACE_API_TOKEN` | Your Hugging Face API token | Yes |
| `OPENAI_API_KEY` | Your OpenAI API key | No (fallback to GPT-2) |

### API Endpoints

- `GET /` - Main application page
- `POST /api/process-image` - Process uploaded image
- `GET /api/health` - Health check endpoint

## 🎯 Usage

1. **Upload Image**: Drag and drop an image or click to browse
2. **Generate Story**: Click the "Generate Story" button
3. **View Results**: See the generated scenario, story, and audio
4. **Listen**: Play the generated audio narration

## 🎨 Customization

### Styling
- Modify `static/style.css` for visual changes
- Update color schemes, fonts, and layouts
- Add custom animations and effects

### Functionality
- Edit `static/script.js` for behavior changes
- Modify `app_flask.py` for backend logic
- Add new AI models or processing steps

### Adding New Features
- Create new API endpoints in Flask
- Add corresponding frontend components
- Update the UI to handle new functionality

## 🚀 Deployment

### Local Development
```bash
python app_flask.py
```

### Production Deployment
1. **Using Gunicorn**:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app_flask:app
   ```

2. **Using Docker**:
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements_flask.txt .
   RUN pip install -r requirements_flask.txt
   COPY . .
   EXPOSE 5000
   CMD ["python", "app_flask.py"]
   ```

3. **Cloud Platforms**:
   - **Heroku**: Add `Procfile` with `web: gunicorn app_flask:app`
   - **AWS**: Use Elastic Beanstalk or Lambda
   - **Google Cloud**: Use App Engine or Cloud Run

## 🔍 Troubleshooting

### Common Issues

1. **API Token Errors**
   - Ensure `.env` file exists and contains valid tokens
   - Check token permissions and quotas

2. **Model Loading Issues**
   - First run may take time to download AI models
   - Check internet connection and firewall settings

3. **Audio Generation Problems**
   - Verify gTTS installation
   - Check system audio drivers

4. **Performance Issues**
   - Reduce image size before upload
   - Use lighter AI models for faster processing

### Debug Mode
Enable debug mode for development:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Hugging Face** for AI models and transformers
- **OpenAI** for language models
- **Flask** for the web framework
- **gTTS** for text-to-speech functionality

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the API documentation

---

**Happy Storytelling! 🎭✨**

