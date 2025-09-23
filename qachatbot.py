"""
Simple Langchain Streamlit App Groq 
A beginner friendly Version focusing on core concepts
"""

import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage


## Page config
st.set_page_config(page_title= "Simple Langchain Streamlit App Groq",page_icon="🤖", layout="wide")

#Title
st.title("🤖 Simple Langchain Chat with Groq")
st.markdown("Learn Langchain basics with Groq's ultra fast Inference")
with st.sidebar:
    st.header("Settings")

    ##API key
    api_key = st.text_input("GROQ API Key", type="password", help= "Get free API at console.groq.com")

    #API model selection
    model_name = st.selectbox(
            "Model",
            ["llama3-8b-8192","gemma2-9b-it"],
            index=0,)
    
    #clear button
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


## Initialize the chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize LLM
@st.cache_resource
def get_chain(api_key, model_name):
    if not api_key:
        return None
    
    ##Initialize the GROQ model
    llm = ChatGroq(groq_api_key = api_key,
             model_name= model_name,
              temperature=0.7,
               streaming= True)
    
    # Create prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant powered by Groq. Answer questions clearly and concisely."),
        ("user","{question}")
    ])
    
    #create chain
    chain = prompt | llm | StrOutputParser()

    return chain

##get the chain
chain = get_chain(api_key, model_name)

if not chain:
    st.warning("Please enter your Groq API Key in the sidebar to start chatting.")
    st.markdown("[Get your free API key here](https://console.groq.com)")
else:
    ##display the chat messages
     for message in st.session_state.messages:
       with st.chat_message(message["role"]):
           st.write(message["content"])

    ## chat input
if question:= st.chat_input("Ask me anything"):
         ## Add user message to session state
         st.session_state.messages.append({"role": "user", "content": question})    
         with st.chat_message("user"):
             st.write(question)

        ## Generate response
         with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""

            try:
                 #Stream response from Groq
                 for chunk in chain.stream({"question": question}):
                     full_response += chunk
                     message_placeholder.markdown(full_response + "|")
                
                 message_placeholder.markdown(full_response)

                 #Add to history
                 st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"Error: {e}")
        
## Examples

st.markdown("---")
st.markdown("###  Try these examples:")
col1, col2  = st.columns(2)
with col1:
    st.markdown("- What is Langchain?")
    st.markdown("- Explain Groq's LPU tech")
with col2:
    st.markdown("- How do I learn programing?")
    st.markdown("- Write a haiku about AI")

##Footer
st.markdown("---")
st.markdown("Built with Langchian & Groq | Experience the Speed!")
