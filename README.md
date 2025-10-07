# 🖼️Transfoeming Image into Speech using GENAI and LLM 🌟♨️
AI tool that generates an Audio short story based on the context of an uploaded image by prompting a GenAI LLM model, Hugging Face AI models together with OpenAI &amp; LangChain. Deployed on Streamlit & Hugging Space Cloud Separately.

# Transforming Images into Speech using LLM

## Overview

This project converts images containing text into speech using a Large Language Model (LLM) and text-to-speech (TTS) technology. It allows users to input an image, extract any text, and generate audio output from the text.

---

## Features

* Extracts text from images (OCR)
* Converts extracted text to natural-sounding speech
* Supports multiple image formats (JPG, PNG, etc.)
* Lightweight and easy-to-use

---

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/<your-username>/Transforming-Image-into-Speech-using-LLM.git
cd Transforming-Image-into-Speech-using-LLM
```

2. **Create a virtual environment**

```bash
python -m venv .venv
# Linux/Mac
source .venv/bin/activate
# Windows
.venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Set up environment variables**

* Create a `.env` file in the project root
* Add your Hugging Face API key or other necessary secrets

```
HUGGINGFACE_TOKEN=your_token_here
```

> **Note:** `.env` is ignored in Git for security.

---

## Usage

1. Run the application:

```bash
python main.py
```

2. Provide the image file path as input.
3. Listen to the generated speech output.

---

## Project Structure

```
Transforming-Images-into-Speech-using-LLM/
│
├─ main.py           # Main script to run the app
├─ requirements.txt  # Python dependencies
├─ .gitignore        # Ignore .env and other sensitive files
├─ README.md         # Project documentation
└─ .env              # Environment variables (ignored)
```

---

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a new branch: `git checkout -b feature-name`
3. Commit your changes: `git commit -m "Description"`
4. Push to your branch: `git push origin feature-name`
5. Create a pull request

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## Acknowledgements

* [Hugging Face](https://huggingface.co/)
* Python OCR libraries (like `pytesseract`)
* TTS libraries (like `pyttsx3` or `gTTS`)

#### Follow me on [![LinkedIn](https://img.shields.io/badge/linkedin-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/gurpreetkaurjethra/) &nbsp; [![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)](https://github.com/GURPREETKAURJETHRA/)

---
"# Image-to-speech" 
