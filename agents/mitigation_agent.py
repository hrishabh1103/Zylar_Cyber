def suggest_action(scored_log: dict) -> dict:
    """
    Suggests mitigation actions.
    """
    result = scored_log.copy()
    
    score = result.get("risk_score", 0)
    attack_type = result.get("attack_type", "")
    
    if score >= 70:
        if "ransomware" in attack_type.lower():
            result["suggested_mitigation"] = f"Isolate Host {result.get('ip_address', 'Unknown')} & Disable SMB Sharing!"
        elif "c2" in attack_type.lower():
            result["suggested_mitigation"] = f"Blacklist C2 Domain & Sand-box IP {result.get('ip_address', 'Unknown')}!"
        else:
            result["suggested_mitigation"] = f"Block IP {result.get('ip_address', 'Unknown')} at Gateway Firewall."
    elif score >= 40:
        if "scan" in attack_type.lower() or "recon" in attack_type.lower():
            result["suggested_mitigation"] = f"Drop packets from {result.get('ip_address', 'Unknown')} (Stealth Mode)."
        else:
            result["suggested_mitigation"] = f"Rate limit IP {result.get('ip_address', 'Unknown')}."
    else:
        result["suggested_mitigation"] = "No action required."
        
    return result
