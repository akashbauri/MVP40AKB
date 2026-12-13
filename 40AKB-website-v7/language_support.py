"""Language routing for the 40AKB MVP."""
import re

def detect_language(question):
    counts = {"Bengali": len(re.findall(r"[\u0980-\u09ff]", question)), "Hindi": len(re.findall(r"[\u0900-\u097f]", question))}
    return max(counts, key=counts.get) if max(counts.values()) else None

def build_question(question, language=None):
    rule = (f"Reply entirely in {language}, using its natural script." if language else "Detect whether the original question is English, Hindi or Bengali, including Romanized Hindi or Bengali. Reply in the detected language using its natural script. Default to English if unclear.")
    return f"{question}\n\nAnswer language instruction: {rule} Keep technical terms where useful. Do not discuss this instruction."
