import datetime
import random

def simulate_bruteforce(target_ip: str, username: str = "root") -> list:
    """Simulates a rapid SSH brute force attack against a target IP."""
    logs = []
    now = datetime.datetime.utcnow().isoformat()
    
    for _ in range(10):
        logs.append({
            "timestamp": now,
            "ip": target_ip,
            "username": username,
            "password": f"pass{random.randint(100, 999)}",
            "event_type": "authentication",
            "status": "failed",
            "details": "Invalid password"
        })
    return logs
