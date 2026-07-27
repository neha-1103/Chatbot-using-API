# 🤖 AI Chatbot using LangChain, Groq & Streamlit

##  Overview

This project is a conversational AI chatbot built using **LangChain**, **Groq's LLM API**, and **Streamlit**. It provides a simple and interactive chat interface where users can ask questions and receive AI-generated responses in real time. The chatbot maintains conversation history during the session, enabling context-aware interactions.

The application demonstrates the integration of modern LLM frameworks with a lightweight web interface, making it suitable for learning, prototyping, and building AI-powered assistants.

---

## Features

* Interactive chat interface built with Streamlit
* Fast inference using Groq LLMs
* LangChain integration for LLM orchestration
* Session-based conversation history
* Secure API key management using environment variables
* Clean and modular project structure
* Easy to extend with memory, RAG, or external tools

---

##  Tech Stack

* **Python 3.11+**
* **LangChain**
* **LangChain-Groq**
* **Groq API**
* **Streamlit**
* **Python Dotenv**

---

## 📁 Project Structure

```text
chatbot/
│── app.py                 # Streamlit frontend
│── chatbot.py             # LangChain chatbot logic
│── .env                   # Groq API key
│── requirements.txt       # Project dependencies
└── README.md
```

---

##  Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repository.git
cd your-repository
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv Agentic
A

**Linux / macOS**

```bash
python3 -m venv Agentic
source Agentic/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

##  Configure the Groq API Key

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

---

##  Run the Application

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```



##  Requirements

```text
streamlit
langchain
langchain-core
langchain-groq
python-dotenv
groq
```

---

##  How It Works

1. The user enters a prompt in the Streamlit chat interface.
2. The prompt and previous conversation are sent to LangChain.
3. LangChain formats the conversation into chat messages.
4. The request is forwarded to Groq's hosted language model.
5. The generated response is returned and displayed in the chat interface.
6. The conversation history is stored for the current session.

---

##  Application Workflow

```text
User
   │
   ▼
Streamlit Frontend
   │
   ▼
LangChain
   │
   ▼
Groq LLM
   │
   ▼
AI Response
```

---

## 📈 Future Enhancements

* Conversation memory
* Response streaming
* Retrieval-Augmented Generation (RAG)
* PDF and document-based question answering
* Voice input and speech synthesis
* Multi-model support
* User authentication
* Chat history export

---

