import streamlit as st
import requests

# FastAPI backend URL
BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Recipe Chatbot", layout="wide")

st.title("🔍 Recipe Chatbot (Ingredients → Recipe)")
st.caption("Backend: FastAPI + local Ollama (phi3:mini)")

# Sidebar: ingredient selection
st.sidebar.header("Ingredients")
default_ings = [
    "egg",
    "onion",
    "tomato",
    "garlic",
    "potato",
    "chicken",
    "rice",
    "cheese",
]
ingredients = st.sidebar.multiselect(
    "Select ingredients:", default_ings, default_ings[:2]
)

st.sidebar.markdown("---")
extra_message = st.sidebar.text_input(
    "Extra request (optional)", "simple recipe"
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_text = st.chat_input("Describe your recipe need, or just press enter with chosen ingredients.")

if user_text or ingredients:
    # Build what we show as the user's message
    display_text = user_text if user_text else f"Recipe using: {', '.join(ingredients)}"

    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": display_text})
    with st.chat_message("user"):
        st.markdown(display_text)

    # Call backend
    with st.chat_message("assistant"):
        with st.spinner("Generating recipe from backend..."):
            try:
                payload = {
                    "ingredients": ingredients,
                    "message": extra_message or user_text,
                }
                resp = requests.post(
                    f"{BACKEND_URL}/generate-recipe",
                    json=payload,
                    timeout=60,
                )
                resp.raise_for_status()
                recipe = resp.json()["recipe"]

                st.markdown(recipe)
                st.session_state.messages.append(
                    {"role": "assistant", "content": recipe}
                )
            except Exception as e:
                st.error(f"Error calling backend: {e}")
