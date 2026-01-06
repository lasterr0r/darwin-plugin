import os
import json
import shutil
from datetime import datetime

class KnowledgeEngine:
    """
    The Cortex: Manages the 'Know-How' evolution.
    Treats knowledge as a first-class citizen with lifecycle management.
    """
    def __init__(self, knowledge_dir="domain/knowledge"):
        self.root = knowledge_dir
        self.index_path = os.path.join(self.root, "knowledge_index.json")
        self.ensure_structure()

    def ensure_structure(self):
        subfolders = ["facts", "procedures", "learned", "failed_attempts"]
        for f in subfolders:
            os.makedirs(os.path.join(self.root, f), exist_ok=True)
        
        if not os.path.exists(self.index_path):
            self._save_index({"entries": [], "last_update": None})

    def _load_index(self):
        with open(self.index_path, 'r') as f:
            return json.load(f)

    def _save_index(self, data):
        with open(self.index_path, 'w') as f:
            json.dump(data, f, indent=2)

    def ingest(self, content, category, tags=None):
        """
        Saves a new piece of knowledge (e.g., a lesson learned).
        """
        timestamp = int(datetime.now().timestamp())
        filename = f"{category}_{timestamp}.md"
        path = os.path.join(self.root, "learned", filename)
        
        with open(path, "w") as f:
            f.write(content)
            
        # Update Index
        index = self._load_index()
        index["entries"].append({
            "path": path,
            "category": category,
            "tags": tags or [],
            "utility_score": 1.0, # Initial score
            "timestamp": timestamp
        })
        self._save_index(index)
        return path

    def retrieve(self, query):
        """
        Simple keyword retrieval. In production, use Vector DB.
        """
        index = self._load_index()
        results = []
        for entry in index["entries"]:
            # Naive match
            if any(q in entry.get("tags", []) for q in query.split()) or \
               query in entry.get("category", ""):
                results.append(entry["path"])
        return results

    def prune(self):
        """
        Archives knowledge with low utility score.
        """
        index = self._load_index()
        active_entries = []
        for entry in index["entries"]:
            if entry.get("utility_score", 1.0) < 0.2:
                # Move to archive (not implemented for demo)
                pass
            else:
                active_entries.append(entry)
        index["entries"] = active_entries
        self._save_index(index)
