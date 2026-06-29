import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="IT Career Guidance Chatbot",
    page_icon="💼",
    layout="centered"
)

faq = pd.read_csv("faq.csv")

questions = faq["question"].tolist()
answers = faq["answer"].tolist()

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

def get_response(user_question):
    user_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match = similarity.argmax()
    score = similarity[0][best_match]

    if score < 0.40:
        return """
Sorry, I couldn't find a relevant answer.

Try asking about:
• AI
• Python
• Web Development
• Cybersecurity
• Cloud Computing
• Data Science
• DevOps
• GitHub
• IT Careers
"""

    return answers[best_match]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.title("💼 IT Career Guidance FAQ Chatbot")

st.write(
    "Ask questions about AI, Web Development, Data Science, Cybersecurity, Cloud Computing, Programming Languages, and IT Careers."
)

st.divider()

user_question = st.text_input(
    "Ask a Question",
    placeholder="Example: What is Python?"
)

col1, col2 = st.columns(2)

with col1:
    ask_btn = st.button("Ask")

with col2:
    clear_btn = st.button("🗑 Clear Chat")

if clear_btn:
    st.session_state.chat_history = []
    st.rerun()

if ask_btn and user_question.strip():

    response = get_response(user_question)

    st.session_state.chat_history.append(
        ("You", user_question)
    )

    st.session_state.chat_history.append(
        ("Bot", response)
    )

st.subheader("💬 Conversation")

for sender, message in st.session_state.chat_history:

    if sender == "You":
        st.success(f"🧑 You: {message}")

    else:
        st.info(f"🤖 Bot: {message}")