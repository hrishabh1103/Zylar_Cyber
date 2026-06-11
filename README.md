<div align="center">
  <h1>🛡️ KAUTILYAM Lite</h1>
  <h3>Autonomous Multi-Agent Cybersecurity Threat Intelligence System</h3>
</div>

## 📖 Project Overview
**KAUTILYAM Lite** is a real-time, AI-driven cybersecurity dashboard that actively monitors, simulates, and classifies cyber-attacks using a **Multi-Agent Pipeline architecture**. 

Unlike traditional static rule-based firewalls, KAUTILYAM incorporates intelligent "agents" that pass data down a sequential pipeline. Each agent is responsible for a specific cognitive piece of analyzing an incoming connection—from normalizing raw logs to assigning critical risk scores and executing mitigation strategies. We have also built a custom **Terminal Simulation Engine** directly into the frontend to instantaneously execute complex attack vectors (like Ransomware or SSH Brute Forcing) and monitor the AI's response in real-time.

---

## 🏗️ Architecture & Tech Stack

The system is decoupled into three primary tiers:

### 1. The Frontend (Client UI)
* **Tech:** `HTML5`, `CSS3` (Custom Variables, CSS Grid/Flexbox), `Vanilla JavaScript`
* **Features:**
  * **Dynamic Dashboard:** Custom-built glassmorphism design that visualizes metrics.
  * **Real-time DOM Updating:** The JavaScript utilizes continuous semi-polling (`fetch` loops) to smoothly inject newly processed threat data directly into the DOM seamlessly.
  * **Interactive Terminal Engine:** A custom-styled terminal captures user input on `Enter`, parses local commands, and asynchronously contacts our API to stream simulated attacks to our SIEM backend.

### 2. The Backend API 
* **Tech:** `Python 3.11`, `FastAPI`, `Pydantic`
* **Features:**
  * **Asynchronous Execution:** Built with FastAPI, the server natively handles asynchronous requests, giving it extremely high throughput.
  * **Background Tasks:** When you launch an attack from the terminal, FastAPI runs the heavy simulation algorithms and pipeline ingestion loops *in the background*, instantly returning a JSON success response to keep the UI perfectly responsive.
  * **Elasticsearch Persistence:** All raw generated logs are synchronously indexed into a localized Elasticsearch cluster (`kautilyam-logs` index) via our `es_client.py` module to form a proper SOC (Security Operations Center) environment layer.

### 3. The Multi-Agent Pipeline (The AI Brain)
* **Tech:** Pure `Python` algorithms falling back to local instances of `Ollama` (Qwen models).
* **Concept:** Inspired by advanced orchestrators like *LangGraph* and *AutoGen*, connections flow through 5 distinct agents inside the `agents/` directory:
  1. **Log Analyzer:** Normalizes unstructured data into clean dictionaries.
  2. **Anomaly Agent:** A sliding-window memory engine holding states per IP (tracking password attempt frequencies, unique port counts, and encrypted file modifications).
  3. **Classifier Agent:** Deterministically categorizes the attack vector leveraging both explicit thresholds and a Large Language Model fallback for edge-case reasoning.
  4. **Risk Agent:** Assigns standard 0-100 severity weights to attacks (e.g., Ransomware hits 95).
  5. **Mitigation Agent:** Proposes the final actionable step for network routers (Rate Limit vs. Immediate Block).

---

## ⚔️ Supported Attack Simulations
The terminal engine supports multiple real-world attack behaviors spanning the Cyber Kill Chain:

1. **`ssh-brute <target_ip> <user>`**
   * *Behavior*: Generates a rapid sequence of overlapping failed authentication attempts.
   * *Agent Response*: Triggers the *frequency velocity* threshold in the Anomaly Agent.
2. **`portscan <target_ip>`**
   * *Behavior*: Scans multiple distinct ports across a randomized array.
   * *Agent Response*: The pipeline tracks unique connection attempts and flags recon activity.
3. **`ransomware <target_ip> <file_name>`**
   * *Behavior*: Executes a massive spike in recursive file_access modifications.
   * *Agent Response*: High-severity alert flagged immediately by the classifier.
4. **`c2-connect <target_ip>`**
   * *Behavior*: Triggers an unknown outbound beaconing signature.
   * *Agent Response*: Identified as Command & Control (C2) with Critical (100) risk.

---

## 🚀 How to Run the Project

1. **(Optional) Start Elasticsearch:**
   ```bash
   docker run -p 9200:9200 -e "discovery.type=single-node" -e "xpack.security.enabled=false" docker.elastic.co/elasticsearch/elasticsearch:8.10.2
   ```

2. **Activate Virtual Environment & Run the API:**
   ```bash
   source .venv/bin/activate
   cd api
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

3. **Interact:** 
   * Navigate to `http://localhost:8000`
   * Type `help` inside the terminal window to see the available simulations!

# Zylar_Cyber
