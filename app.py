import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
import PyPDF2

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.0-flash")

st.title("AI-Powered Study Buddy")
st.write("Explain topics, summarize notes, generate quizzes, and create flashcards.")

def ask_ai(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        return "Gemini free quota is exceeded. Please wait 1 minute and try again."

def extract_pdf_text(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

option = st.sidebar.selectbox(
    "Choose a feature",
    ["Explain Topic", "Summarize Notes", "Generate Quiz", "Generate Flashcards"]
)

if option == "Explain Topic":
    topic = st.text_input("Enter a topic")

    if st.button("Explain"):
        if topic:
            answer = ask_ai(f"Explain {topic} in simple terms for a college student.")
            st.subheader("Explanation")
            st.write(answer)

elif option == "Summarize Notes":
    uploaded_file = st.file_uploader("Upload your notes PDF", type=["pdf"])

    if uploaded_file is not None:
        notes_text = extract_pdf_text(uploaded_file)

        if st.button("Summarize"):
            summary = ask_ai(f"Summarize these notes in simple points:\n\n{notes_text}")
            st.subheader("Summary")
            st.write(summary)

elif option == "Generate Quiz":
    topic = st.text_input("Enter quiz topic")

    if st.button("Generate Quiz"):
        if topic:
            quiz = ask_ai(
                f"Create 5 multiple-choice questions on {topic} with 4 options and answers."
            )
            st.subheader("Quiz")
            st.write(quiz)

elif option == "Generate Flashcards":
    topic = st.text_input("Enter flashcard topic")

    if st.button("Generate Flashcards"):
        if topic:
            cards = ask_ai(
                f"Create 10 flashcards on {topic}. Format as Question and Answer."
            )
            st.subheader("Flashcards")
            st.write(cards)