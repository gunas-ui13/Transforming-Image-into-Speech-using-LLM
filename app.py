import os
# Disable oneDNN custom ops and reduce TF info logs to avoid noisy startup messages.
# Must be set before any library that may import TensorFlow/oneDNN (transformers, torch, etc.).
os.environ.setdefault("TF_ENABLE_ONEDNN_OPTS", "0")
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")  # 0=ALL,1=INFO,2=WARNING,3=ERROR

import time
import re
import tempfile
from typing import Any

import requests
import streamlit as st
from dotenv import load_dotenv, find_dotenv
from transformers import pipeline
from PIL import Image
from gtts import gTTS

# Load environment variables
load_dotenv(find_dotenv())
HUGGINGFACE_API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")

if not HUGGINGFACE_API_TOKEN:
    st.error("❌ Hugging Face API token not found. Please set HUGGINGFACE_API_TOKEN in your environment.")
    st.stop()

# Optional CSS
try:
    from utils.custom import css_code
except ImportError:
    css_code = ""

# ========== Progress Bar ==========
def progress_bar(amount_of_time: int = 100) -> None:
    progress_text = "Please wait, Generative models hard at work..."
    my_bar = st.progress(0, text=progress_text)
    for percent_complete in range(amount_of_time):
        time.sleep(0.02)
        my_bar.progress(percent_complete + 1, text=progress_text)
    time.sleep(1)
    my_bar.empty()

# ========== Image to Text ==========
def clean_caption(caption: str) -> str:
    """
    Clean raw caption from BLIP so it's always safe and kid-friendly.
    """
    forbidden = ["kill", "suicide", "blood", "death", "fight", "gun", "weapon",
                 "violence", "sad", "lost", "parents", "bully", "anxiety", "depression"]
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
        "judged": "noticed kindly"
    }

    for bad, good in replacements.items():
        story = re.sub(rf"\b{bad}\b", good, story, flags=re.IGNORECASE)

    # Keep it short and cheerful
    sentences = re.split(r'(?<=[.!?])\s+', story)
    story = " ".join(sentences[:5])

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
            f"Write a very short and gentle bedtime story for kids, based on this description:\n\n"
            f"{safe_scenario}\n\n"
            f"Make it calm, positive, and magical. Keep it under 6 sentences. "
            f"End with a peaceful bedtime closing such as 'sweet dreams', 'the stars watched over them', "
            f"or 'they slept happily'.\n\nStory:"
        )

        result = story_generator(
            prompt,
            max_new_tokens=150,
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

            return make_story_kid_friendly(story.strip())
        else:
            return "No story generated."
    except Exception as e:
        print(f"❌ Exception during story generation: {e}")
        return "An error occurred while generating the story."

# ========== Text to Speech ==========
def generate_speech_from_text(text: str) -> str | None:
    """
    Convert story text to speech and return path of temp audio file.
    """
    try:
        tts = gTTS(text)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
            tts.save(tmp_file.name)
            return tmp_file.name
    except Exception as e:
        print(f"❌ Exception during audio generation: {e}")
        st.error(f"Exception during audio generation: {e}")
        return None

# ========== Dummy Image Captioning (placeholder) ==========
def generate_text_from_image(uploaded_file) -> str:
    """
    Placeholder for image-to-text (captioning).
    You can replace this with BLIP / CLIP captioning later.
    """
    return "A cheerful student sharing his books with friends in a sunny classroom."

# ========== Main App ==========
def main():
    st.set_page_config(page_title="Image to Story Converter", page_icon="🖼️")
    st.markdown(css_code, unsafe_allow_html=True)

    with st.sidebar:
        st.image("img/gkj.jpg")
        st.markdown("---")
        st.markdown("AI App created by @ Gurpreet Kaur")

    st.title("🖼️ Image-to-Story Converter for Kids")

    uploaded_file = st.file_uploader("Upload an image (JPG, PNG format)", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
        progress_bar()

        scenario = generate_text_from_image(uploaded_file)
        if scenario:
            story = generate_story_from_text(scenario)
            if story:
                audio_path = generate_speech_from_text(story)

                with st.expander("📸 Generated Image Scenario"):
                    st.write(scenario)
                with st.expander("📖 Generated Short Story"):
                    st.write(story)

                if audio_path:
                    st.info("✅ Story audio is ready. Click play below!")
                    st.audio(audio_path, format="audio/mp3")
                else:
                    st.error("❌ Audio file could not be generated.")
            else:
                st.error("❌ Failed to generate the story.")
        else:
            st.error("❌ Failed to generate a scenario from the image.")

if __name__ == "__main__":
    main()
