import os
import streamlit as st
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

from langchain_google_genai import ChatGoogleGenerativeAI

# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

# ==========================================
# Streamlit Page Config
# ==========================================

st.set_page_config(
    page_title="Vignan College Chatbot",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# Header
# ==========================================

st.markdown(
    """
    <div style="text-align:center;padding:10px;">
        <h1 style="color:#003366;">
            🎓 Vignan College Chatbot
        </h1>
        <h4 style="color:gray;">
            AI Powered Student Assistant
        </h4>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# API Key Check
# ==========================================

if not os.getenv("GOOGLE_API_KEY"):
    st.error("GOOGLE_API_KEY is missing in .env file")
    st.stop()

# ==========================================
# System Prompt
# ==========================================

SYSTEM_PROMPT = """
You are Vignan College AI Assistant.

Responsibilities:

1. Help students with academic queries.
2. Assist with Python, AI, ML, DL, Data Science.
3. Answer politely and professionally.
4. Use previous conversation context.
5. Keep responses clear and student-friendly.
"""

# ==========================================
# Prompt Template
# ==========================================

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{query}")
    ]
)

# ==========================================
# Gemini Model
# ==========================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.3
)

# ==========================================
# Output Parser
# ==========================================

parser = StrOutputParser()

# ==========================================
# Chain
# ==========================================

chain = prompt | llm | parser

# ==========================================
# Memory Store
# ==========================================

if "store" not in st.session_state:
    st.session_state.store = {}


def get_session_history(session_id: str):

    if session_id not in st.session_state.store:

        st.session_state.store[session_id] = (
            InMemoryChatMessageHistory()
        )

    return st.session_state.store[session_id]


# ==========================================
# Chatbot
# ==========================================

chatbot = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="query",
    history_messages_key="history"
)

# ==========================================
# Chat Messages
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================================
# Display Existing Messages
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================================
# User Input
# ==========================================

user_input = st.chat_input("Ask your question...")

if user_input:

    # Display User Message

    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Generate Bot Response

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                answer = chatbot.invoke(
                    {"query": user_input},
                    config={
                        "configurable": {
                            "session_id": "student_1"
                        }
                    }
                )

                st.markdown(answer)

            except Exception as e:

                answer = f"Error: {str(e)}"

                st.error(answer)

    # Save Response

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

# ==========================================
# Sidebar
# ==========================================

with st.sidebar:

    st.image(
        "https://img.icons8.com/color/96/graduation-cap.png",
        width=80
    )

    st.title("Vignan College")

    

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []
        st.session_state.store = {}

        st.rerun()
