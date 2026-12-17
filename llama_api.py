import requests
from PIL import Image
import random

def detect_waste_api(image: Image.Image):
    # Simulated pretrained model call using random detection
    labels = ["Plastic Waste", "Chemical Waste", "Medical Waste", "General Waste"]
    detected = random.choice([True, False])
    return detected, random.choice(labels) if detected else ""
