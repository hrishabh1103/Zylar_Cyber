import datetime
import random

def simulate_portscan(target_ip: str) -> list:
    """Simulates a stealthy port scan across multiple common service ports."""
    logs = []
    now = datetime.datetime.utcnow().isoformat()
    
    # Randomly select 10 unique ports to 'scan'
    for port in random.sample(range(20, 1024), 10):
        logs.append({
            "timestamp": now,
            "ip": target_ip,
            "event_type": "network",
            "details": f"Connection attempt to port {port}"
        })
    return logs
