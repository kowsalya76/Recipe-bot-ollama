import json
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "recipes.json"


def build_few_shot_prompt(user_ingredients: list[str]) -> str:
    """
    Load small recipe dataset and build a few-shot prompt
    so the model learns how to map ingredients -> recipe.
    """
    examples = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    examples_text = ""
    for ex in examples:
        ing = ", ".join(ex["ingredients"])
        steps = "\n".join(f"{i+1}. {step}" for i, step in enumerate(ex["steps"]))
        examples_text += f"""
Example:
Ingredients: {ing}
Recipe Title: {ex['title']}
Steps:
{steps}
"""

    user_ing = ", ".join(user_ingredients) if user_ingredients else "Any"

    prompt = f"""
You are a recipe generation assistant. Given a list of ingredients, you must
create a complete recipe: title and clear numbered steps.

Here are some example pairs of ingredients and recipes from a custom dataset:
{examples_text}

Now generate a new recipe.

User ingredients: {user_ing}

Respond in this exact format:
Title: <recipe title>
Steps:
1. ...
2. ...
3. ...
"""

    return prompt
