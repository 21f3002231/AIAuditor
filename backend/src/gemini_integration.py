import os, requests, json
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

def send_to_gemini(scraped_text, combined_rules_sops):
    """
    Send website content + rules/SOP to Gemini 2.0 Flash
    and get structured compliance analysis and alerts.
    """
    headers = {
        "Content-Type": "application/json",
        "X-goog-api-key": GEMINI_API_KEY
    }

    prompt = f"""
You are an AI compliance auditor. 
Analyze the following website content against the provided rules and SOPs.
Respond in JSON format with two keys: "summary" and "alerts".

Rules and SOPs:
{combined_rules_sops}

Website content:
{scraped_text}

Return JSON like:
{{
  "summary": "Overall compliance summary in 2-3 lines.",
  "alerts": [
    {{
      "type": "Violation",
      "message": "Detected missing privacy policy section.",
      "severity": "high"
    }},
    {{
      "type": "Improvement",
      "message": "Add cookie consent banner.",
      "severity": "medium"
    }}
  ]
}}
    """

    body = { "contents": [{ "parts": [{ "text": prompt }] }] }

    response = requests.post(GEMINI_URL, headers=headers, json=body)
    if response.status_code != 200:
        raise Exception(f"Gemini API error {response.status_code}: {response.text}")

    text = response.json()["candidates"][0]["content"]["parts"][0]["text"]
    
    # Try parsing JSON from model response
    try:
        result = json.loads(text)
    except:
        result = {"summary": text[:300], "alerts": []}

    return result
