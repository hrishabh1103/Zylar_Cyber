def normalize(log_entry: dict) -> dict:
    """
    Cleans and normalizes the log entry.
    """
    normalized = {
        "timestamp": log_entry.get("timestamp"),
        "ip_address": log_entry.get("ip", "unknown"),
        "username": log_entry.get("username", "unknown"),
        "password": log_entry.get("password", ""),
        "event_type": log_entry.get("event_type", "unknown"),
        "status": log_entry.get("status", ""),
        "details": log_entry.get("details", "")
    }
    return normalized
