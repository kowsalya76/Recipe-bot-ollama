
# Recipe Bot – Local AI Chatbot (Ollama + FastAPI + Streamlit)

Recipe Bot is a local AI chatbot that suggests recipes from ingredients you type. It uses Ollama (phi3:mini) as the model, a FastAPI backend, and a Streamlit chat UI. 
---

## Features

- Runs fully on your local machine with Ollama (phi3:mini).  
- User types ingredients in natural language (e.g. `egg, onion - simple Indian style`).  
- FastAPI backend exposes `/health` and `/generate-recipe` endpoints.
- Streamlit chat UI shows conversation with the recipe bot.  
- Small custom dataset in `backend/data/recipes.json` used as few‑shot examples to improve recipe quality. 

---

## Project Structure
```
recipe-bot/
├── backend/
│ ├── app.py                # FastAPI API
│ ├── check_ollama.py       # Ollama health check
│ ├── fine_tune_prompt.py   # Builds prompt from recipes.json
│ ├── data/
│ │ └── recipes.json        # Custom recipe examples (ingredients → steps)
│ ├── requirements.txt      # Backend dependencies
│ └── .venv/                # Python virtual environment
├── frontend/
│ ├── app.py                # Streamlit chat UI
│ ├── requirements.txt      # Frontend dependencies
│ └── test_call_backend.py  # Simple script to test /generate-recipe
├── .env                    # OLLAMA_MODEL=phi3:mini
└── README.md
```


---

## Prerequisites

- Python 3.11+  
- Ollama installed and running  
- Model pulled locally:
```
ollama pull phi3:mini
ollama list
```



---

## Backend Setup (FastAPI + Ollama)
```
cd backend
python -m venv .venv
..venv\Scripts\activate
pip install -r requirements.txt
```

Create `.env` in the project root:

OLLAMA_MODEL=phi3:mini


Run the backend:
```
cd backend
..venv\Scripts\activate
python -m uvicorn app:app --reload
```

Useful URLs:
- Docs: http://127.0.0.1:8000/docs  
- Health: http://127.0.0.1:8000/health 

The `/generate-recipe` endpoint:

- Request JSON:

`{
"ingredients": ["egg", "onion"],
"message": "simple recipe"
}`

- Response JSON:

`{
 "recipe": "<generated recipe text>"
}`


---

## Frontend Setup (Streamlit Chat UI)

Re‑use the same virtual environment:
```
cd frontend
..\backend.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```


Open the UI at:

- http://localhost:8501

Example chat inputs:

- `egg, onion`  
- `rice, chicken - quick dinner for 2`  
- `paneer, spinach, tomato - South Indian style`

The app parses ingredients and extra text, calls the FastAPI backend, and displays the recipe response. 

---

## Few‑Shot “Fine‑Tuning” with recipes.json

Instead of full model fine‑tuning, this project uses **few‑shot prompting**:

- `backend/data/recipes.json` stores a small set of example recipes (ingredients, title, steps).  
- `backend/fine_tune_prompt.py` loads this JSON and embeds the examples into the prompt sent to Ollama.

- FastAPI’s `/generate-recipe` endpoint builds a prompt from these examples plus the user’s ingredients, so the model learns to answer in a short, structured recipe format.

You can improve accuracy by adding more examples to `recipes.json` following the same schema.


