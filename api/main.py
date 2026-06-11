from fastapi import FastAPI, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sys
import os
import datetime
import random
import time

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agents.pipeline import PIPELINE_RESULTS, run_pipeline
from config.settings import API_PORT
from elastic.es_client import es_client
from models.llm import generate_safety_recommendations

# Import standalone attack scripts
from attack_scripts.bruteforce import simulate_bruteforce
from attack_scripts.portscan import simulate_portscan
from attack_scripts.ransomware import simulate_ransomware
from attack_scripts.c2_beacon import simulate_c2

app = FastAPI(title="KAUTILYAM Lite API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/logs")
def get_logs():
    return PIPELINE_RESULTS

@app.get("/analysis")
def get_analysis():
    return PIPELINE_RESULTS

class SimulateRequest(BaseModel):
    type: str
    target_ip: str
    username: Optional[str] = None
    file: Optional[str] = None

def generate_and_process_logs(attack_type: str, target_ip: str, username: str, file: str):
    logs = []
    
    # Generate logs dynamically by invoking the external attack modules
    if attack_type == "brute_force":
        logs = simulate_bruteforce(target_ip, username or "root")
    elif attack_type == "port_scan":
        logs = simulate_portscan(target_ip)
    elif attack_type == "ransomware":
        logs = simulate_ransomware(target_ip, file or "sensitive.txt")
    elif attack_type == "c2":
        logs = simulate_c2(target_ip)
        
    for log in logs:
        # Index to ES
        es_client.index_document("simulated_attack", log)
        # Run pipeline
        run_pipeline(log)

@app.post("/api/simulate-attack")
def simulate_attack(req: SimulateRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(generate_and_process_logs, req.type, req.target_ip, req.username, req.file)
    return {"status": "success", "message": f"Simulated {req.type} attack successfully."}

@app.post("/api/ingest-log")
def ingest_log(log_entry: dict):
    # This receives logs from the standalone honeypot process
    es_client.index_document("honeypot_log", log_entry)
    run_pipeline(log_entry)
    return {"status": "success"}

@app.get("/api/assistant-recommendations")
def get_assistant_recommendations():
    if not PIPELINE_RESULTS:
        return {"status": "success", "response": "No threats detected. The network is currently secure."}
        
    # Aggregate attacks for the LLM
    attack_summary = {}
    for res in PIPELINE_RESULTS:
        atype = res.get('attack_type', 'Unknown')
        attack_summary[atype] = attack_summary.get(atype, 0) + 1
        
    context_str = ", ".join([f"{count} instances of {name}" for name, count in attack_summary.items()])
    
    agent_response = generate_safety_recommendations(context_str)
    return {"status": "success", "response": agent_response}

# Mount frontend
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=API_PORT)
