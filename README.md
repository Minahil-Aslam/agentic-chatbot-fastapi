# 🤖 Agentic AI Chatbot with LangGraph, FastAPI & Streamlit

An Agentic AI Chatbot built using **LangChain, LangGraph, FastAPI, and Streamlit**. It allows users to interact with AI models from different providers, customize agent instructions, and optionally enable web search.

## ✨ Features

- **Multiple LLM Providers:** Choose between Groq and OpenAI.
- **LangGraph-powered Agent:** Build an AI agent using LangChain's agent creation framework.
- **Optional Web Search:** Enable Tavily Search to retrieve relevant web information.
- **Custom Agent Instructions:** Define how the AI agent should respond.
- **FastAPI Backend:** Handles requests and communicates with the AI agent.
- **Streamlit Frontend:** Provides a simple and interactive chat interface.
- **Dynamic Model Selection:** Select an available model based on the chosen provider.

## 🛠️ Technologies Used

- Python
- LangChain
- LangGraph
- FastAPI
- Streamlit
- Groq API
- OpenAI API
- Tavily Search API
- Pydantic

## 📁 Project Structure


agentic-chatbot-fastapi/
│
├── ai_agent.py
├── backened.py
├── frontend.py
├── requirements.txt
├── .gitignore
└── .env




## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Minahil-Aslam/agentic-chatbot-fastapi.git
cd agentic-chatbot-fastapi
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API keys

Create a `.env` file in the project root and add your own API keys:

```env
GROQ_API_KEY=your_groq_api_key
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never upload your actual API keys to GitHub.

## 🚀 Run the Application

The application requires two terminals.

**Terminal 1 — Start the FastAPI backend:**

```bash
python backened.py
```

Backend URL: `http://127.0.0.1:9999`

API documentation: `http://127.0.0.1:9999/docs`

**Terminal 2 — Start the Streamlit frontend:**

```bash
streamlit run frontend.py
```

The chatbot interface will open in your browser.

## 🔄 How It Works

1. The user enters a question through the Streamlit interface.
2. Streamlit sends the request to the FastAPI backend.
3. The backend passes the request to the AI agent.
4. The agent uses the selected Groq or OpenAI model.
5. LangChain's agent framework uses LangGraph-powered execution to manage the agent workflow.
6. If web search is enabled, the agent can use Tavily Search.
7. The generated response is returned to the Streamlit interface.

## 👩‍💻 Author

**Minahil Aslam**

[GitHub](https://github.com/Minahil-Aslam)

