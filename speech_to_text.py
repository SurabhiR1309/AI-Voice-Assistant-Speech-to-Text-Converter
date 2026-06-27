import speech_recognition as sr
import time
import os
from collections import Counter
from langdetect import detect
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


# -----------------------------
# Function to Save Transcript as PDF
# -----------------------------
def save_pdf(text):
    doc = SimpleDocTemplate("transcript.pdf")
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>Speech-to-Text Transcript</b>", styles["Title"]))
    story.append(Paragraph(text, styles["BodyText"]))

    doc.build(story)

    print("✅ Transcript saved as transcript.pdf")


# -----------------------------
# Initialize Recognizer
# -----------------------------
recognizer = sr.Recognizer()


# -----------------------------
# Record Audio
# -----------------------------
with sr.Microphone() as source:

    print("=" * 50)
    print("🎤 AI Speech-to-Text Converter")
    print("=" * 50)

    print("Adjusting for background noise...")
    recognizer.adjust_for_ambient_noise(source, duration=1)

    print("\nSpeak now...")

    start = time.time()

    audio = recognizer.listen(source)

    end = time.time()

    duration = end - start


print("\nProcessing...")


# -----------------------------
# Speech Recognition
# -----------------------------
try:

    text = recognizer.recognize_google(audio)

    print("\n" + "=" * 50)
    print("Recognized Text")
    print("=" * 50)
    print(text)

    # -----------------------------
    # Language Detection
    # -----------------------------
    language = detect(text)

    print("\n🌍 Detected Language :", language)

    # -----------------------------
    # Speech Statistics
    # -----------------------------
    words = len(text.split())
    characters = len(text)

    print("\n📊 Speech Statistics")
    print("-" * 30)
    print("Words :", words)
    print("Characters :", characters)
    print(f"Speaking Duration : {duration:.2f} seconds")

    # -----------------------------
    # Most Frequent Words
    # -----------------------------
    counter = Counter(text.lower().split())

    print("\n🔤 Most Frequent Words")

    for word, count in counter.most_common(5):
        print(f"{word} : {count}")

    # -----------------------------
    # Save PDF
    # -----------------------------
    save_pdf(text)

    # -----------------------------
    # Voice Commands
    # -----------------------------
    command = text.lower()

    if "open calculator" in command:
        print("\n🟢 Opening Calculator...")
        os.system("calc")

    elif "open notepad" in command:
        print("\n🟢 Opening Notepad...")
        os.system("notepad")

    elif "open paint" in command:
        print("\n🟢 Opening Paint...")
        os.system("mspaint")

    elif "open command prompt" in command:
        print("\n🟢 Opening Command Prompt...")
        os.system("start cmd")

    elif "open chrome" in command:

        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
        ]

        opened = False

        for path in chrome_paths:
            if os.path.exists(path):
                os.startfile(path)
                opened = True
                print("\n🟢 Opening Chrome...")
                break

        if not opened:
            print("\n❌ Google Chrome not found.")

    else:
        print("\nℹ No voice command detected.")

# -----------------------------
# Exceptions
# -----------------------------
except sr.UnknownValueError:
    print("❌ Sorry! Could not understand your speech.")

except sr.RequestError:
    print("❌ Network Error! Please check your internet connection.")

except Exception as e:
    print("Error:", e)