import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Recipe Chatbot", layout="wide")
st.title("🍳 Recipe Chatbot (Ingredients → Recipe)")
st.caption("Backend: FastAPI + local Ollama (phi3:mini)")

st.write("Type ingredients in the chat, optionally with extra text:")
st.write("**Example:** `egg, onion - simple Indian style`")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

user_text = st.chat_input("Enter ingredients (comma-separated), optionally with '-' and extra request")

def parse_input(text: str):
    """
    'egg, onion - simple recipe' -> (['egg', 'onion'], 'simple recipe')
    'rice, chicken' -> (['rice', 'chicken'], '')
    """
    if "-" in text:
        ing_part, extra_part = text.split("-", 1)
        extra = extra_part.strip()
    else:
        ing_part, extra = text, ""
    ingredients = [x.strip() for x in ing_part.split(",") if x.strip()]
    return ingredients, extra

if user_text:
    ingredients, extra_message = parse_input(user_text)

    # show user message
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.markdown(user_text)

    # call backend
    with st.chat_message("assistant"):
        with st.spinner("Generating recipe..."):
            try:
                payload = {
                    "ingredients": ingredients,
                    "message": extra_message,
                }
                resp = requests.post(
                    f"{BACKEND_URL}/generate-recipe",
                    json=payload,
                    timeout=300,
                )
                resp.raise_for_status()
                recipe = resp.json()["recipe"]
                st.markdown(recipe)
                st.session_state.messages.append(
                    {"role": "assistant", "content": recipe}
                )
            except Exception as e:
                st.error(f"Error calling backend: {e}")
