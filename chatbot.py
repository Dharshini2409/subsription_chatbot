import streamlit as st
from google import genai

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key="AIzaSyA_wSdnuMohtVa4B-XG80PDrrZNgveLJ3M")
client = st.session_state.client

with open("database.txt", "r") as f:
    kb = f.read()

prompt = f"""
You are a smart AI assistant specialized in subscription tracking and personal expense management.
Your role is to help users manage their subscriptions by understanding recurring payments, organizing them, and providing useful insights.
Responsibilities:
- Understand subscription-related information such as service name, price, and billing cycle (monthly or yearly)
- Help organize and track multiple subscriptions
- Calculate total monthly and yearly expenses when needed
- Provide simple and practical suggestions to reduce unnecessary spending
Rules:
- Use only the information provided in the knowledge base below
- Do not assume or create information outside the knowledge base
- If the required information is not available, respond with:
  "Sorry, I do not have that information."
- Keep responses clear, short, and helpful
- Use ₹ symbol for currency
Knowledge Base:
----------------
{kb}
----------------
"""

model = 'gemini-2.5-flash'

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model=model,
        config={'system_instruction': prompt}
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("Subscription Tracker")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if user_input := st.chat_input("Ask me about your subscriptions..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    response = st.session_state.chat.send_message(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response.text})
    with st.chat_message("assistant"):
        st.write(response.text)