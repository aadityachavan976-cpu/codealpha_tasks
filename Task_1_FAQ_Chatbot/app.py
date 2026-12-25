
import streamlit as st
import base64
from pathlib import Path
from chatbot_engine import get_answer

# Page configuration
st.set_page_config(
    page_title="NEXA AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Load background image
image_path = Path(__file__).parent / "assets" / "background.png"

with open(image_path, "rb") as image_file:
    background = base64.b64encode(image_file.read()).decode()

# Custom website styling
st.markdown(f"""
<style>
.stApp {{
    background:
        linear-gradient(
            rgba(7, 15, 30, 0.78),
            rgba(7, 15, 30, 0.85)
        ),
        url("data:image/png;base64,{background}");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: white;
}}

.main .block-container {{
    max-width: 850px;
    padding-top: 2rem;
}}

.hero {{
    text-align: center;
    padding: 25px;
    background: rgba(15, 65, 90, 0.78);
    border: 1px solid rgba(120, 210, 255, 0.3);
    border-radius: 20px;
    margin-bottom: 25px;
    backdrop-filter: blur(10px);
}}

.hero h1 {{
    color: white;
    font-size: 42px;
}}

.hero p {{
    color: #d5e8f0;
    font-size: 16px;
}}

.stChatMessage {{
    background-color: rgba(35, 55, 77, 0.85);
    border-radius: 15px;
    padding: 12px;
}}

div[data-testid="stChatInput"] {{
    border-radius: 15px;
}}

.footer {{
    text-align: center;
    color: #d0e3f0;
    font-size: 13px;
    margin-top: 30px;
}}
</style>
""", unsafe_allow_html=True)


# Website heading
st.markdown("""
<div class="hero">
    <h1>🤖 NEXA AI</h1>
    <p>Ask. Explore. Discover.</p>
    <p>Your intelligent assistant for AI and Technology.</p>
</div>
""", unsafe_allow_html=True)


# Suggested questions
st.subheader("✨ Try asking")

suggestions = [
    "What is Artificial Intelligence?",
    "Explain Machine Learning",
    "What is Deep Learning?",
    "What is NLP?"
]

cols = st.columns(2)

if "messages" not in st.session_state:
    st.session_state.messages = []

for i, question in enumerate(suggestions):
    if cols[i % 2].button(question, key=f"suggestion_{i}"):
        st.session_state.pending_question = question


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
user_question = st.chat_input(
    "Ask me anything about AI and Technology..."
)

# Handle suggested question
if "pending_question" in st.session_state:
    user_question = st.session_state.pop("pending_question")


# Process user's question
if user_question:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    # Generate chatbot answer
    answer = get_answer(user_question)

    # Display chatbot answer
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.markdown(answer)


# Footer
st.markdown("""
<div class="footer">
    Powered by Python | NLTK | TF-IDF | Cosine Similarity
</div>
""", unsafe_allow_html=True)
