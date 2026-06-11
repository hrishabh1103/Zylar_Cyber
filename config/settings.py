import os

ELASTICSEARCH_URL = os.getenv("ELASTICSEARCH_URL", "http://localhost:9200")
ELASTICSEARCH_INDEX = "kautilyam-logs"

OLLAMA_API_URL = os.getenv("OLLAMA_API_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen")

HONEYPOT_PORT = int(os.getenv("HONEYPOT_PORT", "2222"))
API_PORT = int(os.getenv("API_PORT", "8000"))
