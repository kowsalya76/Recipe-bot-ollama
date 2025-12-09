import requests

payload = {
    "ingredients": ["egg", "onion"],
    "message": "simple recipe"
}

try:
    print("Sending request...")
    r = requests.post(
        "http://127.0.0.1:8000/generate-recipe",
        json=payload,
        timeout=300,  # 5 minutes
    )
    print("Status:", r.status_code)
    print("Body (first 500 chars):")
    print(r.text[:500])
except Exception as e:
    print("Error:", e)
