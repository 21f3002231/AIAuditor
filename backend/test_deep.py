import os
import requests

# 🔑 Replace this with your real Gemini API key
API_KEY = "AIzaSyAk3F-gfHfec7bXgOS9BDsTVWtEpVRHgUo"
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

# 🧩 Request body for Gemini
payload = {
    "contents": [
        {
            "parts": [
                {"text": "Say hello, Gemini 2.0 Flash is working!"}
            ]
        }
    ]
}

headers = {
    "Content-Type": "application/json",
    "X-goog-api-key": API_KEY
}

print("🔍 Sending test request to Gemini 2.0 Flash...")

response = requests.post(API_URL, headers=headers, json=payload)

print("✅ Status Code:", response.status_code)
print("📩 Raw Response:")
print(response.text)

# Optional: try to extract model reply cleanly
try:
    data = response.json()
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    print("\n🤖 Gemini says:", text)
except Exception as e:
    print("⚠️ Could not parse response:", e)
