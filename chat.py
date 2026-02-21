import os
import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

os.environ["GROQ_API_KEY"] = ""

chat = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7
)

st.title("🤖 Groq Chat Model")

# Initialize session memory
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a helpful AI assistant.")
    ]

# Display conversation
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    elif isinstance(msg, AIMessage):
        st.chat_message("assistant").write(msg.content)

# Input
if user_input := st.chat_input("Ask something..."):

    st.session_state.messages.append(HumanMessage(content=user_input))
    st.chat_message("user").write(user_input)

    response = chat.invoke(st.session_state.messages)

    st.session_state.messages.append(AIMessage(content=response.content))
    st.chat_message("assistant").write(response.content)