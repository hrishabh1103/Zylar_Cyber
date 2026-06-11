import requests
from config.settings import OLLAMA_API_URL, OLLAMA_MODEL

def classify(text: str) -> str:
    """
    Sends the text (usually log context) to Qwen small model via Ollama
    and retrieves a classification (e.g. 'Brute Force', 'Normal', 'Reconnaissance').
    """
    prompt = (
        f"You are a cybersecurity expert analyzing logs. "
        f"Respond ONLY with a short attack classification (e.g., 'Brute Force', 'Normal', 'Reconnaissance', 'Exploit attempt').\n\n"
        f"Log Context:\n{text}"
    )
    
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=5)
        if response.status_code == 200:
            result = response.json()
            return result.get('response', '').strip()
        else:
            print(f"LLM API Error: {response.status_code} - {response.text}")
            return "Classification Failed"
    except Exception as e:
        print(f"Error calling LLM: {e}")
        return "Unknown"

def generate_safety_recommendations(threat_context: str) -> str:
    """
    Sends the aggregated threat telemetry to the LLM to get strategic safety recommendations.
    """
    prompt = (
        f"You are the Chief Information Security Officer (CISO) for a tech company. "
        f"Review the following recent attack telemetry from our network dashboard and provide "
        f"3 to 5 concise, actionable safety awareness recommendations or mitigations to secure our infrastructure. "
        f"Format your response as a Markdown list.\n\n"
        f"Recent Threats Context:\n{threat_context}"
    )
    
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=10)
        if response.status_code == 200:
            result = response.json()
            return result.get('response', '').strip()
        else:
            print(f"LLM API Error: {response.status_code} - {response.text}")
            return "Unable to generate recommendations at this time."
    except Exception as e:
        print(f"Error calling LLM: {e}")
        return "Assistant error. Local AI node unreachable."
