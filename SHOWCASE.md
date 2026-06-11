# Zylar Lite Showcase Guide

Use these copy-paste terminal commands to easily spin up and showcase the Zylar Lite system. Open multiple terminal tabs to run the background services simultaneously.

## 1. Initial Setup
```bash
# Navigate to the project directory and activate the virtual environment
cd /Users/hrishabh/Downloads/zylar-lite
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Start Elasticsearch (Database)
```bash
# Run Elasticsearch in Docker
docker start zylar-elastic || docker run -d --name zylar-elastic -p 9200:9200 -e "discovery.type=single-node" -e "xpack.security.enabled=false" docker.elastic.co/elasticsearch/elasticsearch:8.10.2
```

## 3. Start Local LLM (AI Fallback)
```bash
# Start the Ollama server
ollama serve

# In a new terminal tab, make sure the model is available:
ollama run qwen
```

## 4. Run the Main Web Application
```bash
# Ensure you are in the project root and virtual environment is activated
cd /Users/hrishabh/Downloads/zylar-lite
source .venv/bin/activate

# Run the backend and frontend server
PYTHONPATH=. python3 -m api.main
```
*Wait for the application to start, then open your browser to [http://localhost:8000](http://localhost:8000) to view the dashboard.*

## 5. Run the SSH Honeypot (Optional)
```bash
# In a new terminal tab, ensure you are in the project root and virtual environment is activated
cd /Users/hrishabh/Downloads/zylar-lite
source .venv/bin/activate

# Start the SSH honeypot server on port 2222
PYTHONPATH=. python3 honeypot/ssh_server.py
```
docker stop zylar-cowrie

PYTHONPATH=. python3 honeypot/ssh_server.py
```

lsof -i :2222 -i :2223
lsof -i :2222
kill -9 81768

ssh randomuser@localhost -p 2223
1
HONEYPOT_PORT=2223 PYTHONPATH=. python3 honeypot/ssh_server.py

```
## 6. Simulating Attacks
Once the web application is running, use the built-in interactive **Web Dashboard Terminal** at [http://localhost:8000](http://localhost:8000) to run these attack simulations. Copy and paste these into the web terminal, not your local Mac terminal:

*   **SSH Brute Force**: `ssh-brute 192.168.1.100 root`
*   **Port Scanning**: `portscan 10.0.0.50`
*   **Ransomware**: `ransomware 172.16.0.10 important_data.docx`
*   **C2 Beacon**: `c2-connect 8.8.8.8`

## Hydra 
hydra -l admin -P passwords.txt -t 1 ssh://127.0.0.1:2223
