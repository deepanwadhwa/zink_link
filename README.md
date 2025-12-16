# Zink Shielded Chatbot 🛡️

Welcome to the **Zink Shielded Chatbot**! This is a privacy-first chat application that lets you talk to powerful AI models (like Google's Gemini) without giving away your personal secrets.

Think of it as a privacy bodyguard for your data.

## How it works

When you chat with this app, here's what happens behind the scenes:

1.  **You type a message**: "I'm meeting John Doe in New York."
2.  **Zink steps in**: Before your message leaves your computer, the `zink` library scans it for sensitive info like names, locations, or dates.
3.  **Redaction**: It replaces the private bits with safe placeholders. So, "John Doe" might become `person_A_REDACTED`.
4.  **Safe Sending**: Only this "sanitized" version is sent to Google's Gemini AI. The AI answers your question without ever knowing who "John Doe" really is.
5.  **Transparency**: You get the answer back, and if you're curious, you can click **"🔒 View what was sent"** to see exactly what the AI saw.

## Key Features

*   **You're in Control**: Use the sidebar to choose exactly what gets hidden (people, locations, dates, etc.). You can even add your own custom labels!
*   **Total Transparency**: We believe you should know what data you're sharing. That's why we let you peek at the redacted message for every single chat.
*   **Smart Context**: Even though the names are hidden, the AI understands the context (e.g., that `person_A` is a person), so the conversation flows naturally.

## Getting Started

1.  **Get your Key**: You'll need a Google Gemini API key.
2.  **Set it up**: Create a `.env` file in this folder and add your key like this:
    ```
    GEMINI_API_KEY=your_api_key_here
    ```
3.  **Run it**: Fire up the app with Streamlit:
    ```bash
    uv run streamlit run app.py
    ```

Enjoy chatting privately!
