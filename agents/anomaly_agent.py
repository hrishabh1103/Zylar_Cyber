from collections import defaultdict
import re

# Memory for different behaviors
ip_attempts = defaultdict(int)        # Keep track of auth attempts
ip_ports = defaultdict(set)           # Keep track of distinct ports scanned
ip_files = defaultdict(int)           # Keep track of files encrypted

def detect(normalized_log: dict) -> dict:
    """
    Detects suspicious behavior using simple frequency counting.
    """
    ip = normalized_log["ip_address"]
    event_type = normalized_log.get("event_type", "")
    details = normalized_log.get("details", "")
    
    enriched = normalized_log.copy()
    enriched["is_anomalous"] = False
    enriched["anomaly_reason"] = ""
    
    if event_type == "authentication":
        ip_attempts[ip] += 1
        attempts = ip_attempts[ip]
        enriched["recent_attempts"] = attempts
        if attempts >= 3:
            enriched["is_anomalous"] = True
            enriched["anomaly_reason"] = "High frequency of access from IP"
            
    elif event_type == "network" and "port" in details.lower():
        # Extact port number if possible
        match = re.search(r"port (\d+)", details)
        if match:
            ip_ports[ip].add(match.group(1))
        ports_count = len(ip_ports[ip])
        enriched["ports_scanned"] = ports_count
        if ports_count >= 3:
            enriched["is_anomalous"] = True
            enriched["anomaly_reason"] = "Multiple ports scanned from IP"
            
    elif event_type == "file_access":
        ip_files[ip] += 1
        files_count = ip_files[ip]
        enriched["files_accessed"] = files_count
        if files_count >= 2: # Ransomware simulated encrypts 5 fast
            enriched["is_anomalous"] = True
            enriched["anomaly_reason"] = "High volume of file modifications"
            
    elif event_type == "network" and "outbound" in details.lower() and "unknown server" in details.lower():
        # C2 pattern
        enriched["is_anomalous"] = True
        enriched["anomaly_reason"] = "Suspicious outbound connection"

    return enriched
