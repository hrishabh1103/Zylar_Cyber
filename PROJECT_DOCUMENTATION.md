# 🛡️ ZYLAR / KAUTILYAM Lite
## Comprehensive Major Project Documentation

---

## 1. Project Overview

**ZYLAR / KAUTILYAM Lite** is a real-time, AI-driven cybersecurity platform designed to actively monitor, simulate, and classify cyber-attacks using an advanced **Multi-Agent Pipeline architecture**.

Unlike traditional static rule-based firewalls that rely on isolated events, this system incorporates intelligent "agents" that pass data down a sequential pipeline. Each agent is responsible for a specific cognitive piece of analyzing an incoming connection—from normalizing raw logs to assigning critical risk scores and autonomously executing mitigation strategies. 

To demonstrate its capabilities, the system features a custom **Terminal Simulation Engine** built directly into the frontend, allowing users to instantaneously execute complex attack vectors (like Ransomware or SSH Brute Forcing) and monitor the AI's response in real-time.

---

## 2. Architecture & Technology Stack

The system is decoupled into three primary tiers to ensure high performance, modularity, and rapid processing.

### Tier 1: The Frontend (Client UI)
* **Technologies:** `HTML5`, `CSS3` (Custom Variables, Grid/Flexbox), `Vanilla JavaScript`
* **Purpose:** Provides a zero-dependency, high-speed, and visually stunning user interface.
* **Key Features:**
  * **Dynamic Dashboard:** A custom-built glassmorphism design that provides a premium, "hacker-aesthetic" SOC (Security Operations Center) environment.
  * **Real-time DOM Updating:** The JavaScript utilizes continuous semi-polling (`fetch` loops) to smoothly inject newly processed threat data directly into the DOM in milliseconds.
  * **Interactive Terminal Engine:** A custom-styled terminal that captures user input, parses local commands, and asynchronously contacts the API to stream simulated attacks.

### Tier 2: The Backend API
* **Technologies:** `Python 3.11`, `FastAPI`, `Pydantic`
* **Purpose:** Serves as the central nervous system, handling incoming attacks, routing logs, and managing asynchronous tasks.
* **Key Features:**
  * **Asynchronous Execution:** Built with FastAPI and Starlette, the server handles multiple concurrent requests without blocking the main server thread.
  * **Background Tasks:** When an attack is launched from the frontend terminal, FastAPI runs the heavy simulation algorithms and pipeline ingestion loops *in the background*, instantly returning a JSON success response to keep the UI perfectly responsive.

### Tier 3: The Multi-Agent Pipeline & Data Storage (The AI Brain)
* **Technologies:** Pure `Python` algorithms, `Ollama` (Qwen models), `Elasticsearch`
* **Purpose:** The cognitive engine of the system that detects, classifies, and mitigates threats.
* **Key Features:**
  * **Elasticsearch Persistence:** All raw generated logs are synchronously indexed into a localized Elasticsearch cluster (`kautilyam-logs` index). Elasticsearch uses an "inverted index" to handle the massive volume of high-velocity security logs, allowing instant querying.
  * **Local LLM Integration:** By running the Qwen model locally via Ollama, the system ensures 100% data privacy and zero external latency for complex classification tasks.

---

## 3. How It Works: The Multi-Agent Workflow

Inspired by advanced orchestrators like *LangGraph* and *AutoGen*, the system breaks down complex reasoning into distinct, specialized agents. When an attack is simulated, the generated log travels through an "assembly line":

1. **The Log Analyzer:** Normalizes unstructured raw log data into clean dictionaries. It extracts the target IP, behavior, and timestamps.
2. **The Anomaly Agent:** Acts as the system's "memory." Using a sliding-window approach, it tracks state per IP (e.g., tracking password attempt frequencies, unique port counts, and encrypted file modifications). If thresholds are crossed, it flags the log as suspicious.
3. **The Classifier Agent:** Deterministically categorizes the attack vector leveraging explicit security rules. If the rule-based system encounters strange, abstract behavior, it falls back to the local Large Language Model (Qwen/Ollama) for a secondary opinion.
4. **The Risk Agent:** Assigns standard numerical risk scores (0-100) to attacks based on severity. (e.g., A port scan might be 60, but Ransomware is 95).
5. **The Mitigation Agent:** Formulates the final actionable step for network routers based on the assigned risk score (e.g., Rate Limit vs. Immediate Block).

Once the decision is made, the frontend instantly pulls this new intelligence and updates the dashboard.

---

## 4. Supported Attack Simulations

The built-in terminal engine supports multiple real-world attack behaviors spanning the Cyber Kill Chain:

| Simulation Command | Attack Behavior | Agent Response |
| :--- | :--- | :--- |
| `ssh-brute <target_ip> <user>` | Generates a rapid sequence of overlapping failed authentication attempts. | Triggers the *frequency velocity* threshold in the Anomaly Agent. |
| `portscan <target_ip>` | Scans multiple distinct ports across a randomized array. | The pipeline tracks unique connection attempts and flags recon activity. |
| `ransomware <target_ip> <file_name>` | Executes a massive spike in recursive file access and modifications. | High-severity alert flagged immediately by the classifier. |
| `c2-connect <target_ip>` | Triggers an unknown outbound beaconing signature. | Identified as Command & Control (C2) with Critical (100) risk. |

---

## 5. Deployment & Execution Guide

### Prerequisites
* Python 3.8+
* Docker (for Elasticsearch)
* Ollama (with the `qwen` model pulled)

### 1. Start Core Dependencies
```bash
# Start existing container or run a new one if it doesn't exist
docker start zylar-elastic || docker run -d --name zylar-elastic -p 9200:9200 -e "discovery.type=single-node" -e "xpack.security.enabled=false" docker.elastic.co/elasticsearch/elasticsearch:8.10.2

# Start Ollama (ensure qwen model is downloaded: ollama run qwen)
ollama serve
```

### 2. Run the Main Application
```bash
# Navigate to the project root
cd /path/to/zylar-lite

# Activate virtual environment
source .venv/bin/activate

# Install dependencies (if first time)
pip install -r requirements.txt

# Run the API and Dashboard
PYTHONPATH=. python3 -m api.main
# OR
cd api && uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Access and Interact
1. Open your web browser and navigate to `http://localhost:8000`.
2. Use the terminal in the dashboard to launch simulations (e.g., type `help` or `ssh-brute 192.168.1.100 root`).
3. Watch the Multi-Agent pipeline detect and mitigate the threat in real-time.

---
*Generated for Zylar Lite Major Project Submission.*
