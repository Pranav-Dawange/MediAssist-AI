# tts_generator.py
from gtts import gTTS
import os

def generate_tts(text, filename, language='en'):
    tts = gTTS(text=text, lang=language, slow=False)
    tts.save(filename)
    return filename

# Sample TTS generations
if __name__ == "__main__":
    instructions = [
        "Take Amoxicillin 500mg three times daily for 7 days. Remember to take with food.",
        "Your prescription for Metformin is 500mg twice daily with meals. Continue for 30 days.",
        "Use the inhaler twice daily, once in the morning and once at bedtime. Shake well before use."
    ]
    
    for i, instruction in enumerate(instructions, 1):
        filename = f"prescription_instruction_{i}.mp3"
        generate_tts(instruction, filename)
        print(f"Generated {filename}")