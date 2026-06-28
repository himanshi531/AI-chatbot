import os
from datetime import datetime

import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv

# ------------------------------
# Load API Key
# ------------------------------
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("❌ Gemini API Key not found. Please check your .env file.")
    st.stop()

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

# ------------------------------
# Page Configuration
# ------------------------------
st.set_page_config(
    page_title="Himanshi AI Assistant",
    page_icon="🤖",
    layout="wide",
)

# ------------------------------
# Custom CSS
# ------------------------------
st.markdown("""
<style>

.main {
    padding-top: 20px;
}

.block-container{
    padding-top:2rem;
}

h1{
    color:#2E86DE;
}

footer{
    visibility:hidden;
}

</style>
""", unsafe_allow_html=True)

# ------------------------------
# Sidebar
# ------------------------------
with st.sidebar:

    st.title("🤖 Himanshi AI")

    st.markdown("### Google Gemini 2.5 Flash")

    st.divider()

    if st.button("🆕 New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.download_button(
        "📥 Download Chat",
        data="\n".join(
            [
                f"{m['role'].capitalize()}: {m['content']}"
                for m in st.session_state.get("messages", [])
            ]
        ),
        file_name="chat_history.txt",
        mime="text/plain",
        use_container_width=True,
    )

    st.divider()

    st.subheader("📊 Chat Statistics")

    total_messages = len(st.session_state.get("messages", []))

    st.metric("Messages", total_messages)

    st.write("📅", datetime.now().strftime("%d %B %Y"))

    st.write("⚡ Model: Gemini 2.5 Flash")

    st.divider()

    st.subheader("ℹ About")

    st.info(
        """
AI Chatbot built using

• Python

• Streamlit

• Google Gemini API

Developed by

**Himanshi Nagar**
"""
    )

# ------------------------------
# Main Title
# ------------------------------
st.title("🤖 Himanshi AI Assistant")

st.caption("Powered by Google Gemini 2.5 Flash")

st.divider()

# ------------------------------
# Session State
# ------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------------------
# Display Chat History
# ------------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ------------------------------
# Chat Input
# ------------------------------
prompt = st.chat_input("Ask me anything...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("🤖 Gemini is thinking..."):

            try:

                history = ""

                for msg in st.session_state.messages:

                    role = (
                        "User"
                        if msg["role"] == "user"
                        else "Assistant"
                    )

                    history += f"{role}: {msg['content']}\n"

                response = model.generate_content(history)

                answer = response.text

            except Exception as e:

                answer = f"""
⚠ Unable to generate response.

Error:

{e}
"""

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )

# ------------------------------
# Footer
# ------------------------------
st.divider()

st.caption(
    "Developed by Himanshi Nagar | AI Internship Project | Powered by Google Gemini"
)