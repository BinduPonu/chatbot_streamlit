

from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq


# load the env variables
load_dotenv()

# streamlit page setup
st.set_page_config(
    page_title="Chatbot",
    page_icon="🤖",
    layout="centered",
)
st.title("💬 Generative AI Chatbot")

# initiate chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# show chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# llm initiate
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0,
)

# input box
user_prompt = st.chat_input("Ask Chatbot...")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    response = llm.invoke(
        input = [{"role": "system", "content": "You are a helpful assistant"}, *st.session_state.chat_history]
    )
    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)


       
        # the flow of the code is as follows:
        # 1. The user inputs a prompt in the chat input box.
        # 2. The user's message is displayed in the chat interface and added to the chat history.
        # 3. The chatbot generates a response using the ChatGroq model, taking into account the entire chat history for context.
        # 4. The assistant's response is displayed in the chat interface and added to the chat history for future interactions.
#     user query

# display user query

# save query to chat_history

# send the chat_history to llm

# get response form llm

# save response in chat history

# display llm response

# [{"role": "system", "content": "You are a helpful assistant"},{"role": "user", "content": "What is ML?"}]