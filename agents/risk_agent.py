def assign_score(classified_log: dict) -> dict:
    """
    Assigns a risk score (0-100) based on attack type.
    """
    result = classified_log.copy()
    
    attack_type = result.get("attack_type", "").lower()
    
    score = 10  # default normal
    
    if "ransomware" in attack_type:
        score = 95
    elif "c2 connect" in attack_type or "c2" in attack_type:
        score = 100
    elif "brute force" in attack_type:
        score = 70
    elif "port scan" in attack_type:
        score = 60
    elif "exploit" in attack_type or "sql" in attack_type:
        score = 90
    elif "recon" in attack_type:
        score = 40
        
    result["risk_score"] = score
    return result
