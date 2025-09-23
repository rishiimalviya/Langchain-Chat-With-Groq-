# Simple Langchain Streamlit Chatbot with Groq

A beginner-friendly chatbot app built with [Streamlit](https://streamlit.io/) and [Langchain](https://python.langchain.com/) using Groq's ultra-fast inference models. This project demonstrates the basics of building a conversational AI interface with modern LLM APIs.

---

## Features
- Chat with Groq LLMs (Llama3, Gemma2)
- Streamlit web interface with chat history
- API key and model selection via sidebar
- Example prompts for quick start

---

## Setup Instructions

1. **Clone the repository**
2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate  # On Windows
   # or
   source .venv/bin/activate      # On Linux/Mac
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # or, if requirements.txt is missing:
   pip install streamlit langchain langchain-groq langchain-core
   ```
4. **Set up your `.env` file**
   - Add your API keys (see `.env` example):
     ```env
     GOOGLE_API_KEY=your_google_api_key
     GROQ_API_KEY=your_groq_api_key
     ```
5. **Run the app**
   ```bash
   streamlit run qachatbot.py
   ```

---

## Common Errors & How They Were Resolved

### 1. `ModuleNotFoundError: No module named 'langchain_groq'`
- **Cause:** The `langchain-groq` package was not installed in the active virtual environment.
- **Solution:**
  - Activated the correct virtual environment.
  - Ran `pip install langchain-groq` to install the missing package.

### 2. `Import ... could not be resolved` (in VS Code)
- **Cause:** VS Code was not using the correct Python interpreter or the environment was not refreshed after installing packages.
- **Solution:**
  - Restarted VS Code.
  - Ensured the interpreter was set to `.venv`.

### 3. `Fatal error in launcher: Unable to create process using ...`
- **Cause:** The global `streamlit` command was pointing to a different Python installation, not the virtual environment.
- **Solution:**
  - Used `.venv/Scripts/python.exe -m streamlit run qachatbot.py` to ensure the correct environment was used.

### 4. Typos and Logic Errors in Code
- **Cause:** The original code had typos, missing imports, and logic errors (e.g., wrong key names, missing assignments, invalid markdown).
- **Solution:**
  - Fixed all typos and logic errors in `qachatbot.py`.
  - Added missing imports and corrected the chat logic.

### 5. `.env` File Formatting Issues
- **Cause:** Quotes and commented-out lines in `.env` could cause parsing issues.
- **Solution:**
  - Cleaned up `.env` to only include necessary keys, without quotes or commented lines.

---

## Project Structure

```
.
├── qachatbot.py         # Main Streamlit app
├── langchainbasics.ipynb  # (Optional) Notebook for Langchain experiments
├── .env                # API keys (not committed)
└── README.md            # Project documentation
```

---

## Credits
- [Langchain](https://python.langchain.com/)
- [Groq](https://console.groq.com/)
- [Streamlit](https://streamlit.io/)

---

## License
This project is for educational purposes only.
