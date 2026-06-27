# 🎤 AI Voice Assistant & Speech-to-Text Converter

## 📌 Project Overview

AI Voice Assistant & Speech-to-Text Converter is an Artificial Intelligence-based desktop application developed using Python. The application captures live voice input through the microphone, converts speech into text using Google's Speech Recognition API, analyzes the spoken content, generates a PDF transcript, detects the spoken language, and executes predefined voice commands.

This project demonstrates the practical implementation of Artificial Intelligence, Natural Language Processing (NLP), and Speech Recognition technologies to build an interactive voice-controlled assistant.

---

## 🎯 Features

- 🎤 Real-time Speech-to-Text Conversion
- 🌍 Automatic Spoken Language Detection
- 📄 Automatic PDF Transcript Generation
- 📊 Speech Statistics
  - Total Words
  - Total Characters
  - Speaking Duration
  - Most Frequently Used Words
- 🤖 Voice-Controlled Desktop Commands
- 🎙️ Background Noise Adjustment
- 💻 Simple Command-Line Interface

---

## 🛠️ Technologies Used

- Python
- SpeechRecognition
- Google Speech Recognition API
- ReportLab
- LangDetect
- Collections (Counter)
- OS Module

---

## 📂 Project Structure

```
AI-Voice-Assistant/
│
├── speech_to_text.py
├── transcript.pdf
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

1. The application initializes the microphone.
2. Background noise is reduced automatically.
3. The user speaks into the microphone.
4. Audio is converted into text using Google's Speech Recognition API.
5. The spoken language is detected.
6. Speech statistics are calculated.
7. The transcript is saved as a PDF.
8. If a supported voice command is recognized, the corresponding desktop application is launched.

---

## 🧠 AI/ML Concepts Used

This project demonstrates the use of Artificial Intelligence through speech recognition and Natural Language Processing.

Concepts covered include:

- Automatic Speech Recognition (ASR)
- Natural Language Processing (NLP)
- Language Identification
- Voice-Based Human-Computer Interaction
- Audio Processing
- Speech Analytics

---

## 📦 Libraries Used

- SpeechRecognition
- ReportLab
- LangDetect
- Collections
- OS
- Time

---

## ▶️ Installation

### Clone the Repository

```bash
git clone <repository-link>
```

### Navigate to Project

```bash
cd AI-Voice-Assistant
```

### Install Dependencies

```bash
pip install SpeechRecognition
pip install PyAudio
pip install langdetect
pip install reportlab
```

Or

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python speech_to_text.py
```

---

## 📥 Input

Live voice input captured through the system microphone.

---

## 📤 Output

The application provides:

- Recognized Speech
- Detected Language
- Word Count
- Character Count
- Speaking Duration
- Most Frequent Words
- PDF Transcript
- Voice Command Execution

---

## 📊 Sample Output

```
==================================================
AI Voice Assistant & Speech-to-Text Converter
==================================================

Speak now...

Recognized Text

Open Calculator

Detected Language : en

Speech Statistics

Words : 2

Characters : 15

Speaking Duration : 1.84 seconds

Most Frequent Words

open : 1
calculator : 1

Transcript saved as transcript.pdf

Opening Calculator...
```

---

## 🗣️ Supported Voice Commands

The assistant currently supports the following commands:

- Open Calculator
- Open Notepad
- Open Paint
- Open Command Prompt
- Open Google Chrome

Additional commands can easily be added to extend the assistant's capabilities.

---

## 💡 Applications

- Personal Voice Assistant
- Desktop Automation
- Accessibility Tools
- Voice-Controlled Computing
- Lecture & Meeting Transcription
- Note Taking
- Productivity Enhancement
- Educational AI Projects

---

## 🚀 Future Enhancements

Possible improvements include:

- Continuous Real-Time Listening
- Wake Word Detection (e.g., "Hey Assistant")
- Voice Authentication
- Emotion Detection from Speech
- Speech Translation
- Text-to-Speech Responses
- GUI using Tkinter or PyQt
- Django/Flask Web Interface
- AI Chatbot Integration
- Open Websites using Voice
- Control System Volume
- Send Emails using Voice
- Voice-Based File Search
- AI Summarization of Long Transcripts
- Save Transcripts in DOCX and TXT Formats

---

## ✅ Current Functionality

✔ Live Speech Recognition

✔ Automatic Background Noise Adjustment

✔ Speech-to-Text Conversion

✔ Spoken Language Detection

✔ PDF Transcript Generation

✔ Speech Statistics

✔ Word Frequency Analysis

✔ Desktop Voice Commands

✔ Simple CLI Interface

---

## 📖 Learning Outcomes

Through this project, the following concepts were explored:

- Speech Recognition
- Artificial Intelligence Applications
- Natural Language Processing
- Voice Command Processing
- Desktop Automation
- PDF Report Generation
- Audio Signal Processing
- Python Library Integration

---

## 👨‍💻 Author

Developed as an Artificial Intelligence and Machine Learning project to demonstrate speech recognition, natural language processing, desktop automation, and voice-controlled computing using Python.