#Chatboat
#import os
from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# load env variables
load_dotenv()

#streamlit page setup - emojidb.org
st.set_page_config(
    page_title="🗪 chatbot",
    page_icon="🖼",
    layout="centered",
    )

title="💬 Generatve AI Chatbot"
st.title(title)

#initiate chat history

if "chat_history" not in st.session_state:
    st.session_state.chat_history =[]

#show chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


#llm initiate
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.0
)

#input user
user_prompt = st.chat_input("Ask chatbot...")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role":"user","content":user_prompt})

    response = llm.invoke(
        input=[{"role":"system","content":"You are a helpful assistant"}, *st.session_state.chat_history]
    )

    assistant_response = response.content
    st.session_state.chat_history.append({"role":"assistant", "content":assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)

