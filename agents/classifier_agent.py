from models.llm import classify as llm_classify

def classify(enriched_log: dict) -> dict:
    """
    Classifies attack based on rules first, then falls back to AI.
    """
    result = enriched_log.copy()
    
    # 1. Rule-based first
    event_type = result.get("event_type", "")
    details = result.get("details", "").lower()
    
    if event_type in ("authentication", "ssh_auth_attempt"):
        result["attack_type"] = "Brute Force"
        result["classification_source"] = "Rule"
        return result
        
    if event_type == "network" and result.get("ports_scanned", 0) >= 3:
        result["attack_type"] = "Port Scan"
        result["classification_source"] = "Rule"
        return result
        
    if event_type == "file_access":
        result["attack_type"] = "Ransomware"
        result["classification_source"] = "Rule"
        return result
        
    if event_type == "network" and "outbound" in details and "unknown server" in details:
        result["attack_type"] = "C2 Connect"
        result["classification_source"] = "Rule"
        return result
        
    # 2. If unclear (e.g. fewer attempts, but strange passwords, etc.), call AI
    context = (
        f"IP: {result.get('ip_address', 'unknown')} "
        f"Username: {result.get('username', 'unknown')} "
        f"Password: {result.get('password', '')} "
        f"Attempts: {result.get('recent_attempts', 0)}"
    )
    
    ai_classification = llm_classify(context)
    
    # Format edge cases or empty
    if not ai_classification or ai_classification == "Classification Failed":
        result["attack_type"] = "Normal (Unclassified)"
    else:
        result["attack_type"] = ai_classification
        
    result["classification_source"] = "AI_Model"
    
    return result
