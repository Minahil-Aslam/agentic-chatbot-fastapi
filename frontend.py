#Step1: Setup UI with streamlit (model provider, model, system prompt, web_search, query

import requests
import streamlit as st

st.set_page_config(
    page_title="LangGraph AI Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🤖 LangGraph AI Agent")

with st.sidebar:
    st.header("Agent settings")

    provider = st.radio("Model provider", ["Groq", "OpenAI"])

    models = {
        "Groq": ["openai/gpt-oss-120b"],
        "OpenAI": ["gpt-4o-mini"],
    }
    selected_model = st.selectbox("Model", models[provider])

    if provider == "OpenAI":
        st.caption("Requires an OpenAI API key and available API credits.")

    allow_web_search = st.checkbox("Allow web search")

    system_prompt = st.text_area(
        "Agent instructions",
        value="You are a helpful assistant. Keep answers concise.",
        height=100,
    )

user_query = st.chat_input("Ask your agent a question")

API_URL="http://127.0.0.1:9999/chat"


if user_query and user_query.strip():
    question = user_query.strip()

    with st.chat_message("user"):
        st.text(question)

    payload = {
        "model_name": selected_model,
        "model_provider": provider,
        "system_prompt": system_prompt,
        "messages": [question],
        "allow_search": allow_web_search,
    }

    with st.chat_message("assistant", avatar="🤖"):
        try:
            with st.spinner("Getting an answer…"):
                response = requests.post(API_URL, json=payload, timeout=60)
                response.raise_for_status()
                reply = response.json()
        except requests.ConnectionError:
            st.error("Could not connect to FastAPI. Check that backened.py is running.")
        except requests.Timeout:
            st.error("The agent took too long to respond. Try again.")
        except requests.HTTPError as error:
            st.error(
                f"Backend returned HTTP {error.response.status_code}. "
                "Check the FastAPI terminal for details."
            )
        except requests.RequestException:
            st.error("Could not read the backend response.")
        else:
            if isinstance(reply, dict) and "error" in reply:
                st.error(reply["error"])
            elif isinstance(reply, str) and reply.strip():
                st.markdown(reply)
            else:
                st.error("The backend did not return an answer.")
         
        
