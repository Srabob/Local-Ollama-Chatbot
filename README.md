🤖 Local Ollama Chatbot 
A private, web-based chatbot powered by Meta's Llama 3.2 and LangChain. This application provides a modern ChatGPT-like experience while running entirely on your local machine for 100% data privacy.

🌟 Key Features
Modern Web UI: Built with Streamlit for a clean, responsive chat interface.

Persistent Session Memory: Uses Streamlit Session State to maintain conversation context.

100% Private: No external API calls; your data never leaves your hardware.

Llama 3.2 Optimized: Fine-tuned prompt templates for high-quality responses from the Llama 3.2 model.

📁 Project Structure
```text
local-ollama-chatbot/
├── .gitignore          # Prevents heavy venv files from being pushed to GitHub
├── main.py             # Streamlit application logic & LangChain orchestration
├── README.md           # Project documentation
└── requirements.txt    # Project dependencies (Streamlit, LangChain, Ollama)
🛠️ Getting Started
1. Prerequisites
Python 3.10+

Ollama: Download here.

Model Setup: Run the following in your terminal:

Bash
ollama pull llama3.2
2. Installation
Clone the repository and enter the directory:

Bash
git clone https://github.com/srabob/local-ollama-chatbot.git
cd local-ollama-chatbot
3. Setup Virtual Environment
Create and activate your environment:

Bash
# Create
python -m venv chatbot

# Activate (Windows)
.\chatbot\Scripts\activate

# Activate (macOS/Linux)
source chatbot/bin/activate
4. Install Dependencies
Bash
pip install -r requirements.txt
🚀 Usage
Launch the web application using the Streamlit command:

Bash
python -m streamlit run main.py
Local URL: http://localhost:8501

Open the link in your browser to start chatting with your local AI.

🧠 Technical Overview
This project demonstrates the transition from a terminal-based script to a stateful web application.

Orchestration: Managed by LangChain Expression Language (LCEL).

Memory: Implemented via st.session_state to store message history and provide the LLM with relevant conversation context.

UI/UX: Utilizes st.chat_message and st.chat_input for a seamless user experience.

📜 License
Distributed under the MIT License. See LICENSE for more information.