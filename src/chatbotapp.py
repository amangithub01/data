import streamlit as st
import ollama

st.set_page_config(page_title="TKR Chatbot", layout="centered")
st.title("TKR Chatbot")

# required message to maintan the conversation
if "messages" not in st.session_state:
    st.session_state.messages = []
    
#show the conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        
prompt = st.chat_input("I am your assistant, how can I help you?")

if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
        
st.session_state.messages.append({"role":"user","content":prompt})

#Fetch the response from ollama model

with st.chat_message("assistant"):
    response_placeholder =st.empty()
    full_response = ""
    
    try:
        stream = ollama.chat(
            model ='gemma:2b',
            messages =st.session_state.messages,
            stream = True
        )
        for chunk in stream:
            content = chunk['message']['content']
            full_response += content
            response_placeholder.markdown(full_response + " ")
            
        response_placeholder.markdown(full_response)
        st.session_state.messages.append({"role":"assistant","content":full_response})
    except Exception as e:
        st.error(f"Error connecting ollama model: gemma:2b {e}")
