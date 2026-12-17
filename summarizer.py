def get_summary(label):
    summaries = {
        "Plastic Waste": "Avoid burning plastics. Use gloves and dispose in recyclable bins.",
        "Organic Waste": "Handle with care to avoid contamination. Compost if possible.",
        "Metal Waste": "Avoid contact with sharp edges. Recycle at proper facility.",
        "E-waste": "Avoid touching circuits. Dispose at e-waste centers.",
        "Chemical Waste": "Use mask and gloves. Keep away from children.",
        "Medical Waste": "Highly infectious. Use biohazard bags and follow medical guidelines.",
        "General Waste": "Sort and dispose responsibly. Reduce and reuse when possible."
    }
    return summaries.get(label, "No specific precautions found.")
