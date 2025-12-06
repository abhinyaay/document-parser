import requests
import json

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2"

CATEGORIES = [
    "IFTA",
    "Corporation",
    "INFO",
    "IRP",
    "Permits",
    "Title Transfer",
    "Driver Files",
    "Clean Truck Check",
    "Invoices",
    "Drug Test",
    "DOT",
    "Manual_Verification"
]

def classify_text_ollama(text):
    """
    Classifies text into one of the defined trucking categories using Ollama.
    """
    if not text:
        return "Manual_Verification"

    # Specific rule for SOI California -> Corporation
    if "soi california" in text.lower() or "statement of information" in text.lower():
         return "Corporation"

    truncated_text = text[:3000] # truncate for speed/context

    prompt = f"""
    You are a logistics document classifier.
    Classify the following document text into ONE of these categories:
    {CATEGORIES}

    Rules:
    - If it contains 'California Statement of Information', classify as 'Corporation'.
    - If you are UNSURE or the document content is ambiguous/scant, classify as 'Manual_Verification'.
    - Return ONLY the exact category name.

    Document Text:
    {truncated_text}
    """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload)
        if response.status_code == 200:
            result = response.json()
            category = result.get("response", "").strip()
            
            # Clean up potential extra chars (like quotes or periods)
            clean_category = category.strip(".'\" ")
            
            # Fuzzy match to known categories to be safe
            for cat in CATEGORIES:
                if cat.lower() == clean_category.lower():
                    return cat
            
            # If still valid (exact match)
            if clean_category in CATEGORIES:
                return clean_category
                
            return "Manual_Verification" # Fallback if LLM hallucinates
        else:
            print(f"Ollama API Error: {response.status_code}")
            return "Manual_Verification"
    except Exception as e:
        print(f"Connection Error (is Ollama running?): {e}")
        return "Manual_Verification"
