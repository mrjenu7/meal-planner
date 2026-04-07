import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def generate_meal_plan(goal, preference):

    prompt = f"""
You are a professional dietitian.

Create a one-day meal plan based on:

Goal: {goal}
Preference: {preference}

Include:
- Breakfast
- Lunch
- Dinner
- Snacks

Keep it healthy and balanced.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error: {result}"