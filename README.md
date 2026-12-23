# Student Chatbot 🎓

An AI-powered chatbot designed to assist students with academic queries using Google Gemini and LangChain.

## 📌 Project Overview

Student Chatbot is a conversational AI application that helps students get answers to academic questions in a simple and interactive way.

The chatbot is designed to provide student-friendly explanations related to Python, Artificial Intelligence, Machine Learning, Deep Learning, and Data Science.

## 🎯 Objectives

- Build an AI-powered student assistant.
- Integrate Google Gemini using LangChain.
- Understand prompt engineering and conversation history.
- Develop an interactive chatbot interface using Streamlit.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini (Gemini 3.5 Flash-lite)
- LangChain
- Python-dotenv

## ✨ Features

- Interactive chat interface.
- AI-generated responses using Google Gemini.
- Maintains conversation context during a chat session.
- Clear chat option.
- Student-focused academic assistance.

## ⚙️ Concepts Learned

- Large Language Models (LLMs)
- Prompt templates
- LangChain model integration
- Output parsing
- Conversation memory
- API key management
- Streamlit application development

## 🏗️ Application Workflow

1. Student enters a question through the Streamlit interface.
2. The question and conversation history are passed to the prompt template.
3. LangChain sends the formatted prompt to Google Gemini.
4. Gemini generates a response.
5. The response is displayed in the chat interface.
6. Conversation history is maintained during the session.

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/binduenugula8543/Student-chatbot.git
cd Student-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API key

Create a `.env` file in the project directory:

```env
GOOGLE_API_KEY=your_google_api_key
```

Never upload your actual API key to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

## 📚 What I Learned

Through this project, I gained practical exposure to integrating an LLM with LangChain, designing prompts, maintaining conversation context, managing API keys, and building an interactive application using Streamlit.

## 🔮 Future Improvements

- Add document-based question answering using RAG.
- Integrate a vector database.
- Improve response accuracy with academic resources.
- Add support for more student-related features.

## 👩‍💻 Author

**Bindu Enugula**

GitHub: [binduenugula8543](https://github.com/binduenugula8543)
