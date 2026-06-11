from agents.log_analyzer import normalize
from agents.anomaly_agent import detect
from agents.classifier_agent import classify
from agents.risk_agent import assign_score
from agents.mitigation_agent import suggest_action

# Global list acting as in-memory storage for the API frontend
# We keep latest N to avoid memory leak if long-running
PIPELINE_RESULTS = []
MAX_RESULTS = 100

def run_pipeline(raw_log: dict):
    print(f"--- Pipeline Started for IP: {raw_log.get('ip')} ---")
    
    # 1. Log Analyzer
    step1 = normalize(raw_log)
    
    # 2. Anomaly Agent
    step2 = detect(step1)
    
    # 3. Classifier Agent
    step3 = classify(step2)
    
    # 4. Risk Agent
    step4 = assign_score(step3)
    
    # 5. Mitigation Agent
    final_result = suggest_action(step4)
    
    # Store in memory
    PIPELINE_RESULTS.insert(0, final_result)
    if len(PIPELINE_RESULTS) > MAX_RESULTS:
        PIPELINE_RESULTS.pop()
        
    print(f"Pipeline Result -> Score: {final_result['risk_score']} | Type: {final_result['attack_type']} | Action: {final_result['suggested_mitigation']}")
    return final_result

def get_latest_results(limit: int = 10):
    return PIPELINE_RESULTS[:limit]
