import json
import requests
from datetime import datetime

def receive_event(event_type: str, details: dict):
    """
    Receives an event from the honeypot, adds a timestamp,
    and sends it to the main API for processing so it shows on the dashboard.
    """
    log_entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "event_type": event_type,
        **details
    }
    
    # 1. Log locally
    print(f"[{log_entry['timestamp']}] Logged: {json.dumps(log_entry)}")
    
    # 2. Send to main API to update dashboard
    try:
        requests.post("http://localhost:8000/api/ingest-log", json=log_entry)
    except Exception as e:
        print(f"Failed to send log to API dashboard: {e}")
