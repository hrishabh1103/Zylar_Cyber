import datetime

def simulate_c2(target_ip: str) -> list:
    """Simulates an outbound beacon to a Command and Control (C2) server."""
    logs = []
    now = datetime.datetime.utcnow().isoformat()
    
    logs.append({
        "timestamp": now,
        "ip": target_ip,
        "event_type": "network",
        "details": "Suspicious outbound connection to unknown server"
    })
    
    return logs
