import os
import base64
import requests
import PIL.Image
import textwrap
from IPython.display import Markdown

# Ollama configuration
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")

def to_markdown(text):
    text = text.replace('•', '  *')
    return Markdown(textwrap.indent(text, '> ', predicate=lambda _: True))

def encode_image_to_base64(image_path):
    """Encode image to base64 for Ollama API"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def flowchart_image_to_text(image_path):
    """Convert flowchart image to text using Ollama with vision capabilities"""
    try:
        # Check if Ollama is running
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags")
        if response.status_code != 200:
            raise Exception("Ollama is not running. Please start Ollama first.")
        
        # Encode image to base64
        image_base64 = encode_image_to_base64(image_path)
        
        # Prepare the request payload
        payload = {
            "model": OLLAMA_MODEL,
            "prompt": "Write description for this picture in English about 100 words.",
            "images": [image_base64],
            "stream": False
        }
        
        # Make request to Ollama
        response = requests.post(f"{OLLAMA_BASE_URL}/api/generate", json=payload)
        
        if response.status_code == 200:
            result = response.json()
            return result.get('response', 'No response generated')
        else:
            raise Exception(f"Error calling Ollama API: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"Error in flowchart_image_to_text: {e}")
        return f"Error processing image: {str(e)}"


# flowchart_image_to_text("images.jpg")