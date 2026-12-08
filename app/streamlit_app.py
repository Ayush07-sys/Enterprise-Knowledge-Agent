
import os

import requests
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Northstar Enterprise AI Assistant",
    page_icon="🏢",
    layout="wide"
)

API_URL = os.getenv(
    "NORTHSTAR_API_URL",
    "http://127.0.0.1:8000"
)


# --------------------------------------------------
# CUSTOM HEADER
# --------------------------------------------------

st.title("🏢 Northstar Enterprise AI Assistant")

st.caption(
    "Your AI-powered assistant for company knowledge, "
    "policies, procedures, and business data."
)

st.divider()


# --------------------------------------------------
# API CONNECTION STATUS
# --------------------------------------------------

@st.cache_data(ttl=15)
def check_api_health():

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        response.raise_for_status()
        return True

    except requests.RequestException:
        return False


api_healthy = check_api_health()

if api_healthy:
    st.success("Connected to Northstar AI backend")
else:
    st.error(
        "Cannot connect to the AI backend. "
        "Please make sure FastAPI is running."
    )


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("About the Assistant")

    st.write(
        "The Northstar Enterprise AI Assistant uses "
        "Retrieval-Augmented Generation, LangGraph, "
        "ChromaDB, Ollama, and DuckDB."
    )

    st.divider()

    st.subheader("Capabilities")

    st.markdown(
        """
        - 📚 Company policy search
        - 👥 Employee information
        - 🎫 IT ticket analytics
        - 💰 Purchase order information
        - 🛡️ Security procedures
        - 📊 Customer and support data
        """
    )

    st.divider()

    if st.button("Clear conversation", use_container_width=True):

        st.session_state.messages = []
        st.rerun()


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

question = st.chat_input(
    "Ask something about Northstar Technologies..."
)


# --------------------------------------------------
# SEND QUESTION TO FASTAPI
# --------------------------------------------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Northstar AI is thinking..."):

            try:

                response = requests.post(
                    f"{API_URL}/chat",
                    json={"question": question},
                    timeout=900
                )

                response.raise_for_status()

                result = response.json()

                answer = result.get(
                    "answer",
                    "The assistant returned no answer."
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.Timeout:

                error_message = (
                    "The request timed out. "
                    "Please try again."
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })

            except requests.exceptions.RequestException as error:

                error_message = (
                    f"Unable to reach the AI backend: {error}"
                )

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
