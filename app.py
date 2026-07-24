"""
app.py

This is the MAIN file of SmartTutor AI. Running this file starts the app:
    streamlit run app.py

This file is the HOME PAGE. It shows a welcome message, the app logo,
and feature cards explaining what the app can do.

Streamlit automatically turns every .py file inside the "pages/" folder
into a page in the sidebar menu - we don't need extra code for that.
"""

import streamlit as st

# ---- Basic page setup (must be the first Streamlit command) ----
st.set_page_config(
    page_title="SmartTutor AI",
    page_icon="🎓",
    layout="wide"
)

# ---- Sidebar ----
st.sidebar.title("🎓 SmartTutor AI")
st.sidebar.write("Your personal AI-powered study companion.")
st.sidebar.markdown("---")
st.sidebar.write("👈 Choose a feature from the menu above.")

# ---- Logo + Welcome message ----
logo_col, title_col = st.columns([1, 4])

with logo_col:
    st.image("assets/logo.png", width=120)

with title_col:
    st.title("Welcome to SmartTutor AI")
    st.write(
        "An AI study assistant that helps you learn faster - "
        "ask questions, summarize PDFs, generate quizzes, and chat with your notes."
    )

st.markdown("---")

# ---- Feature cards ----
st.subheader("What can SmartTutor AI do?")

# We use 4 columns so the cards sit neatly side-by-side
col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container(border=True):
        st.markdown("### 🤖 AI Tutor")
        st.write("Ask any question and get a simple, clear explanation.")

with col2:
    with st.container(border=True):
        st.markdown("### 📄 PDF Summarizer")
        st.write("Upload a PDF and get a short summary with key points.")

with col3:
    with st.container(border=True):
        st.markdown("### 📝 Quiz Generator")
        st.write("Generate 5 or 10 MCQs from any topic or PDF.")

with col4:
    with st.container(border=True):
        st.markdown("### 💬 Chat with PDF")
        st.write("Upload a PDF and ask questions directly about it.")

st.markdown("---")
st.info("Use the sidebar on the left to get started with any feature.")
