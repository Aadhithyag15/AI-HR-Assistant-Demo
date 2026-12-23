import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="AI HR Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI HR Assistant")
st.write("Your smart assistant for HR-related questions.")

api_key = st.secrets.get("OPENAI_API_KEY", "")

if not api_key:
    st.warning("Please configure your OpenAI API key to start.")
    st.stop()

client = OpenAI(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful HR Assistant. "
                "Answer questions about HR policies, "
                "leave management, recruitment, resumes, "
                "interview preparation and workplace topics. "
                "Give clear, professional and concise answers. "
                "Do not invent company-specific policies."
            )
        }
    ]

for message in st.session_state.messages[1:]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Ask your HR question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=st.session_state.messages
                )

                answer = response.choices[0].message.content
                st.write(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
