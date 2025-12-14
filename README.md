# 🤖 Groq LLM CLI Chatbot

A simple **command-line chatbot** powered by **Groq-hosted LLaMA 3.1** using **LangChain**. This project demonstrates how to build a conversational agent with chat history, environment-based API key management, and a clean CLI interface.

---

## ✨ Features

* Uses **Groq LLaMA‑3.1‑8B‑Instant** model
* Built with **LangChain agents**
* Maintains **chat history** for contextual conversations
* Simple **CLI-based interaction**
* Environment variable–based API key handling

---

## 🧠 How It Works

1. Loads the `GROQ_API_KEY` from environment variables using `python-dotenv`
2. Creates a LangChain agent backed by Groq’s LLaMA model
3. Accepts user input from the terminal
4. Sends the full chat history to the agent on each turn
5. Prints the assistant’s response and continues until the user exits

---

## 🛠️ Tech Stack

* **Python 3.9+**
* **LangChain**
* **Groq LLM (LLaMA 3.1 8B Instant)**
* **python-dotenv**

---

## 📦 Installation

### 1️⃣ Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Setup

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Or export it directly:

### macOS / Linux

```bash
export GROQ_API_KEY="your_groq_api_key_here"
```

### Windows (PowerShell)

```powershell
setx GROQ_API_KEY "your_groq_api_key_here"
```

---

## ▶️ Running the Chatbot

```bash
python main.py
```

You’ll see:

```text
Welcome to the Groq LLM Chatbot! Type 'bye' or 'exit' to quit.
```

### Example Session

```text
You: What is the capital of France?
Chatbot: The capital of France is Paris.

You: bye
Chatbot: Goodbye!
```

---

## 📂 Project Structure

```text
project-root/
├── main.py            # CLI chatbot script
├── requirements.txt   # Python dependencies
├── .env               # API key (not committed)
└── README.md
```

---

## ⚠️ Notes & Limitations

* This is a **CLI-only** chatbot (no web UI)
* No tools are enabled (pure conversational agent)
* Designed for experimentation and learning

---

## 🚀 Possible Extensions

* Add tools (web search, calculators, RAG)
* Convert to Streamlit or FastAPI
* Add conversation persistence (DB or file)
* Add system prompt customization

---

## 📜 Disclaimer

This project is for **educational and experimental purposes only**. Model responses may be inaccurate or outdated. Always verify critical information.

---

Built using **Groq + LangChain**
