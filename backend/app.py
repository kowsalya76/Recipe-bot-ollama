from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import ollama
import os

app = FastAPI()
MODEL_NAME = os.getenv("OLLAMA_MODEL", "phi3:mini")


class RecipeRequest(BaseModel):
    ingredients: List[str]
    message: Optional[str] = None


class RecipeResponse(BaseModel):
    recipe: str


@app.get("/health")
async def health():
    return {"status": "ok", "model": MODEL_NAME}


@app.post("/generate-recipe", response_model=RecipeResponse)
async def generate_recipe(req: RecipeRequest):
    try:
        ings = ", ".join(req.ingredients)
        extra = req.message or ""
        prompt = (
            f"You are a expert recipe assistant.\n"
            f"Ingredients: {ings}\n"
            f"Extra request: {extra}\n\n"
            "Return a VERY short, precise recipe:\n"
            "Title: <max 6 words>\n"
            "1. One clear cooking step.\n"
            "2. Second clear step.\n"
            "3. Third clear step.\n"
            "Keep total answer under 60 words."
            )

        print("Calling Ollama with prompt...")  # debug
        resp = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            options={
                "num_predict": 96,   # small, speeds up a lot
                "temperature": 0.3   # lower = more focused / accurate
                },
                )
        content = resp["message"]["content"]
        print("Ollama responded")  # debug

        content = resp["message"]["content"]
        return RecipeResponse(recipe=content)
    except Exception as e:
        print("Error in /generate-recipe:", e)  # debug
        raise HTTPException(status_code=500, detail=str(e))
