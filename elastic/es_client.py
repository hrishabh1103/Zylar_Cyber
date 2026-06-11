from elasticsearch import Elasticsearch
from config.settings import ELASTICSEARCH_URL, ELASTICSEARCH_INDEX

class ESClient:
    def __init__(self):
        self.es = None
        self.connect()

    def connect(self):
        try:
            self.es = Elasticsearch([ELASTICSEARCH_URL])
            # Attempt to ping to verify connection
            if not self.es.ping():
                self.es = None
                return False
            self._ensure_index()
            print("Connected to Elasticsearch successfully.")
            return True
        except Exception as e:
            self.es = None
            return False

    def _ensure_index(self):
        if self.es and not self.es.indices.exists(index=ELASTICSEARCH_INDEX):
            self.es.indices.create(index=ELASTICSEARCH_INDEX)
            print(f"Created Elasticsearch index: {ELASTICSEARCH_INDEX}")

    def index_document(self, doc_type: str, document: dict):
        if not self.es:
            # Try to reconnect lazily if it failed on startup
            if not self.connect():
                print(f"Skipping ES insertion, ES not connected. Doc: {document}")
                return False
            
        try:
            document["doc_type"] = doc_type
            res = self.es.index(index=ELASTICSEARCH_INDEX, document=document)
            return res['result'] == 'created'
        except Exception as e:
            print(f"Error indexing to ES: {e}")
            self.es = None # Reset connection on hard failure
            return False

es_client = ESClient()
