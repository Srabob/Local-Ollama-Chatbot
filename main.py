from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

# 1. Setup the AI Model
template = """You are a helpful assistant. 
History: {context}
Question: {question}
Answer:"""

model = OllamaLLM(model="llama3.2")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

# 2. Streamlit UI Header
st.title("🤖 Local Llama Chatbot")

# 3. Initialize Memory (Session State)
if "messages" not in st.session_state:
    st.session_state.messages = [] # For the UI bubbles
    st.session_state.context = ""  # For the AI's memory

# 4. Show previous messages on the screen
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# 5. Handle New User Input
if user_input := st.chat_input("Say something..."):

    # Show user input in a bubble
    st.chat_message("user").write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get response from AI
    with st.spinner("Thinking..."):
        result = chain.invoke({"context": st.session_state.context, "question": user_input})

    # Show AI response in a bubble
    st.chat_message("assistant").write(result)
    
    # Update Memory
    st.session_state.messages.append({"role": "assistant", "content": result})
    st.session_state.context += f"\nUser: {user_input}\nAI: {result}"

