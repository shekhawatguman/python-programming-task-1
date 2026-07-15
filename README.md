# 🎙️ Python Voice Assistant

A Python-based Voice Assistant that listens to spoken commands and performs useful tasks such as telling the time, searching the web, sending emails, setting reminders, fetching weather information, and answering general knowledge questions.

---

## Features

### Beginner Features

- 🎤 Voice recognition using SpeechRecognition
- 🔊 Text-to-Speech using pyttsx3
- 👋 Responds to greetings
- 🕒 Tells the current time
- 📅 Tells today's date
- 🌐 Performs Google searches
- ❌ Graceful error handling for unrecognized speech

### Advanced Features

- 🧠 Natural Language Processing (NLP)
- 📧 Send emails using SMTP
- ⏰ Set voice reminders
- 🌦️ Live weather updates using OpenWeatherMap API
- 📚 Answer general knowledge questions
- ⚙️ Custom commands using `config.json`

---

## Project Structure

```
voice_assistant/
│
├── assistant.py
├── speech_engine.py
├── weather.py
├── reminder.py
├── email_service.py
├── config.json
├── requirements.txt
├── README.md
└── .env (optional)
```

---

## Requirements

- Python 3.10 or newer
- Microphone
- Internet connection (for speech recognition, weather, and web search)

---

## Installation

### 1. Clone the project

```bash
git clone https://github.com/yourusername/voice-assistant.git
cd voice-assistant
```

Or simply download the project as a ZIP file.

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Configure the project

Open **config.json** and update:

- Your OpenWeatherMap API Key
- Your email address
- Your email app password

Example:

```json
{
  "weather": {
    "api_key": "YOUR_API_KEY"
  },
  "email": {
    "sender_email": "example@gmail.com",
    "app_password": "YOUR_APP_PASSWORD"
  }
}
```

---

## Running the Assistant

```bash
python assistant.py
```

The assistant will start listening through your microphone.

---

## Voice Commands

### Greetings

```
Hello
Hi
Good Morning
```

---

### Time

```
What time is it?
Tell me the time.
```

---

### Date

```
What is today's date?
Tell me the date.
```

---

### Google Search

```
Search Python programming
Search machine learning
Search weather in Delhi
```

---

### Weather

```
What's the weather?
Weather in Mumbai
Tell me today's weather
```

---

### Reminder

```
Set reminder for 30 seconds to drink water

Reminder 60 to stretch

Set reminder for 5 minutes
```

---

### Email

```
Send an email

Email John

Send email to example@gmail.com
```

---

### General Knowledge

```
Who is Albert Einstein?

What is Artificial Intelligence?

Tell me about India.
```

---

### Exit

```
Exit

Quit

Stop
```

---

## Technologies Used

- Python
- SpeechRecognition
- PyAudio
- pyttsx3
- Requests
- NLTK
- Transformers
- Wikipedia API
- SMTP

---

## Privacy

This project processes the following information:

- Voice is captured only while the assistant is actively listening.
- By default, `SpeechRecognition` using `recognize_google()` sends audio to Google's speech recognition service for transcription.
- Weather requests send the requested city name to the weather service.
- Email functionality uses your configured SMTP credentials to send messages.
- The assistant does not intentionally store voice recordings or conversation history unless you add that functionality.

For better security:

- Store secrets in a `.env` file instead of hardcoding them.
- Never commit API keys or email passwords to a public repository.

---

## Future Improvements

- Wake-word detection ("Hey Assistant")
- Offline speech recognition
- Voice authentication
- Smart home integration
- Spotify control
- Google Calendar integration
- WhatsApp messaging
- Face recognition
- ChatGPT integration
- Desktop GUI using Tkinter or PyQt

---

## Troubleshooting

### Microphone not detected

- Check your microphone permissions.
- Ensure PyAudio is installed correctly.

---

### Speech Recognition is not working

- Check your internet connection.
- Speak clearly in a quiet environment.

---

### Weather not working

- Verify your OpenWeatherMap API key.
- Check that the city name is valid.

---

### Email not sending

- Verify your SMTP settings.
- Use an app-specific password if required by your email provider.
- Ensure your email provider allows SMTP access.

---

## Author

Developed as a Python Voice Assistant project.

---

## License

This project is released under the MIT License.

