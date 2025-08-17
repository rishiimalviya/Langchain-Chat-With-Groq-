"""
Simple Langchain Streamlit App Groq 
A beginner friendly Version focusing on core concepts
"""

import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
import io

load_dotenv()

st.set_page_config(page_title="Simple Langchain Streamlit App Groq", page_icon=":robot_face:", layout="wide")
st.title("🤖 Simple Langchain Chat with Groq")
st.caption("Learn Langchain basics with Groq's ultra-fast inference!")


with st.sidebar:
    st.header("Settings")
    # Load API key from .env if available
    default_groq_key = os.getenv("GROQ_API_KEY", "")
    api_key = st.text_input("GROQ API Key", value=default_groq_key, type="password", help="Get free API at console.groq.com")
    # Model selection
    model_name = st.selectbox(
        "Model",
        ["llama3-8b-8192", "gemma2-9b-it"],
        index=0,
    )
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.05, help="Controls randomness of output.")
    # Clear button
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    # Download chat history
    if st.session_state.get("messages"):
        chat_str = "\n".join([f"{m['role'].capitalize()}: {m['content']}" for m in st.session_state.messages])
        st.download_button("Download Chat History", chat_str, file_name="chat_history.txt")


## Initialize the chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Initialize LLM chain
@st.cache_resource(show_spinner=False)
def get_chain(api_key, model_name, temperature):
    if not api_key:
        return None
    llm = ChatGroq(
        groq_api_key=api_key,
        model_name=model_name,
        temperature=temperature,
        streaming=True
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant powered by Groq. Answer questions clearly and concisely."),
        ("user", "{question}")
    ])
    chain = prompt | llm | StrOutputParser()
    return chain

chain = get_chain(api_key, model_name, temperature)

if not chain:
    st.warning("Please enter your Groq API Key in the sidebar to start chatting.")
    st.markdown("[Get your free API key here](https://console.groq.com)")
else:
    # Display the chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Chat input
    question = st.chat_input("Ask me anything")
    if question:
        if not question.strip():
            st.warning("Please enter a valid question.")
        else:
            st.session_state.messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.write(question)
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                full_response = ""
                with st.spinner("Groq is thinking..."):
                    try:
                        for chunk in chain.stream({"question": question}):
                            full_response += chunk
                            message_placeholder.markdown(full_response + "|")
                        message_placeholder.markdown(full_response)
                        st.session_state.messages.append({"role": "assistant", "content": full_response})
                    except Exception as e:
                        st.error(f"Error: {e}")
        
## Examples


st.markdown("---")
st.caption("Built with Langchain & Groq | Experience the Speed!")



