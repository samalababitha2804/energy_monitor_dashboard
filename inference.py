from PIL import Image
import random

def detect_waste_user_model(image: Image.Image):
    # Simulated detection logic
    labels = ["Plastic Waste", "Organic Waste", "Metal Waste", "E-waste"]
    detected = random.choice([True, False])
    return detected, random.choice(labels) if detected else ""
