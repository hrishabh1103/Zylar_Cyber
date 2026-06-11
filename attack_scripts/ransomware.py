import datetime

def simulate_ransomware(target_ip: str, file_name: str) -> list:
    """Simulates rapid encryption of sensitive files across a network file share."""
    logs = []
    now = datetime.datetime.utcnow().isoformat()
    
    # Simulate encrypting multiple files including the requested one
    for i in range(10):
        target_f = file_name if i == 0 else f"file{i}_{file_name}"
        logs.append({
            "timestamp": now,
            "ip": target_ip,
            "event_type": "file_access",
            "file": target_f,
            "details": f"File encrypted: {target_f}"
        })
    return logs
