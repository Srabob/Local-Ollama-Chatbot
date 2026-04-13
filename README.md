🤖 Local Ollama Chatbot
A professional, lightweight Python chatbot powered by Meta's Llama 3.2 and managed via LangChain. This project runs entirely on your local hardware, ensuring 100% data privacy and zero latency from external APIs.

🌟 Key Features
Complete Privacy: No data is sent to the cloud; everything stays on your machine.

Contextual Memory: Uses LangChain's state management to remember previous parts of the conversation.

Optimized Performance: Specifically configured for the Llama 3.2 model for a balance of speed and intelligence.

Virtual Environment Ready: Includes a clean setup guide to keep your global Python installation tidy.
## 📁 Project Structure

```text
local-ollama-chatbot/
├── .gitignore          # Instructions for Git to ignore the virtual environment
├── main.py             # The core Python logic for the chatbot
├── README.md           # Project documentation and setup guide
└── requirements.txt    # List of dependencies (LangChain, Ollama, etc.)

🛠️ Getting Started
1. Prerequisites
Python 3.10+

Ollama: Download Ollama here.

Download the Model: Open your terminal and run:

Bash
ollama pull llama3.2
2. Installation
Clone this repository and navigate into the folder:

Bash
git clone https://github.com/srabob/local-ollama-chatbot.git
cd local-ollama-chatbot
3. Setup Virtual Environment
Create and activate a virtual environment to manage dependencies:

Bash
# Create the environment
python -m venv chatbot

# Activate it (Windows)
.\chatbot\Scripts\activate

# Activate it (macOS/Linux)
source chatbot/bin/activate
4. Install Dependencies
Install the necessary libraries using the provided requirements file:

Bash
pip install -r requirements.txt
🚀 Usage
Run the chatbot by executing the main script:

Bash
python main.py
To Chat: Simply type your message and hit Enter.

To Exit: Type exit to close the session.

🧠 Technical Overview
This chatbot uses the OllamaLLM class from LangChain to interface with the local Ollama server.

The conversation flow is managed by a ChatPromptTemplate that injects a {context} variable. This variable stores the history of the current session, allowing the model to answer follow-up questions accurately.

Python
# The core logic behind the memory
context += f"\nUser: {user_input}\nAI: {result}"
📜 License
This project is licensed under the MIT License - see the LICENSE file for details.
