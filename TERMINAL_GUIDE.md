# 🚀 ZYLAR / KAUTILYAM Lite Terminal Guide

This guide provides step-by-step instructions with the exact terminal commands required to run all components of the ZYLAR/KAUTILYAM Lite system from scratch.

## 1. Initial Setup

Before running the application, make sure your Python virtual environment is set up and dependencies are installed.

```bash
# Navigate to the project directory
cd /Users/hrishabh/Downloads/zylar-lite

# Create a virtual environment (if you haven't already)
python3 -m venv .venv

# Activate the virtual environment
source .venv/bin/activate

# Install the required dependencies
pip install -r requirements.txt
```

## 2. Start Core Dependencies

The system relies on Elasticsearch for logging and a local LLM for AI operations.

### Start Elasticsearch (Required)
The system requires an Elasticsearch instance running on port 9200 to store logs and analyze threats.

```bash
# Start existing container or run a new one if it doesn't exist
docker start zylar-elastic || docker run -d --name zylar-elastic -p 9200:9200 -e "discovery.type=single-node" -e "xpack.security.enabled=false" docker.elastic.co/elasticsearch/elasticsearch:8.10.2
```

### Start Local LLM / Ollama (Required for AI Fallback)
The Classifier Agent falls back to an Ollama model (`qwen`) to make complex decisions. Ensure you have Ollama installed and the model is pulled.

```bash
# Start the Ollama server (if not already running as a background service)
ollama serve

# In a new terminal, ensure the qwen model is downloaded
ollama run qwen
```

## 3. Run the Main Application

The core system consists of a FastAPI backend that hosts the simulation engine, agentic pipeline, and the frontend dashboard. 

**Note**: To prevent `ModuleNotFoundError: No module named 'api'` (which happens if python can't find the `api` module in your current path), always run the application from the root project directory (`zylar-lite`) and set the `PYTHONPATH`, or run `uvicorn` from inside the `api` folder.

**Method A: Running via Python Module (Recommended)**
```bash
# From the root zylar-lite directory
# Ensure your virtual environment is activated
source .venv/bin/activate

PYTHONPATH=. python3 -m api.main
```

**Method B: Running via Uvicorn explicitly**
```bash
# From the root zylar-lite directory
# Ensure your virtual environment is activated
source .venv/bin/activate

# Change to the api directory
cd api

# Run the uvicorn server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Once running, the dashboard and interactive terminal will be available at: [http://localhost:8000](http://localhost:8000)

## 4. Run the SSH Honeypot (Optional)

If you want to actively listen for real SSH attacks (instead of simulated ones from the dashboard), you can start the SSH Honeypot server. It listens on port 2222 by default and feeds failed authentication attempts directly into your log pipeline.

```bash
# Open a new terminal
cd /Users/hrishabh/Downloads/zylar-lite
source .venv/bin/activate

# Start the Honeypot script
PYTHONPATH=. python3 honeypot/ssh_server.py
```

## 5. Simulating Attacks

Once the main application (Step 3) is running, you don't need to run standalone Python attack scripts in the terminal. Instead, you simulate attacks directly through the custom terminal built into the **Web Dashboard** at `http://localhost:8000`.

**Commands you can type inside the web dashboard terminal:**
- `help` - Show all available commands
- `ssh-brute <ip_address> <username>` - Simulate SSH Brute Force
- `portscan <ip_address>` - Simulate NMAP Port Scanning
- `ransomware <ip_address> <filename>` - Simulate Ransomware file encryption
- `c2-connect <ip_address>` - Simulate outbound Command and Control beacon
