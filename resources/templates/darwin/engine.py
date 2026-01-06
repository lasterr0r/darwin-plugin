import os
import time
import yaml
import shutil
import threading
import subprocess
import json
from queue import Queue, Empty
from flask import Flask, Response
from datetime import datetime

# Core Components
from .judger import Judger
from .skill_manager import SkillManager
from .knowledge_engine import KnowledgeEngine

class DarwinEngine:
    def __init__(self, config_path="config.yaml"):
        with open(config_path) as f:
            self.config = yaml.safe_load(f)
            
        self.app_name = self.config.get("app_name", "Darwin App")
        self.log_queue = Queue()
        self.status = {"phase": "init", "state": "idle"}
        
        # The Trinity of Subsystems
        self.judger = Judger(self.config)
        self.skills = SkillManager(self.config['paths']['skills'])
        self.cortex = KnowledgeEngine(self.config['paths']['knowledge'])
        
        # Web Server
        self.app = Flask(__name__)
        self._setup_routes()

    def log(self, message, level="info"):
        timestamp = datetime.now().isoformat()
        entry = {"timestamp": timestamp, "level": level, "message": message}
        print(f"[{level.upper()}] {message}")
        self.log_queue.put(entry)

    def run_claude(self, prompt):
        """Generic wrapper to call Claude via CLI."""
        self.log(f"🤖 Agent Call: {prompt[:60]}...", "debug")
        try:
            res = subprocess.run(
                ["claude", "-p", prompt], 
                capture_output=True, 
                text=True,
                env={**os.environ, "IS_SANDBOX": "1"}
            )
            if res.returncode != 0:
                self.log(f"Error: {res.stderr}", "error")
                return None
            return res.stdout.strip()
        except Exception as e:
            self.log(f"Execution Error: {e}", "error")
            return None

    def structural_evolution(self):
        """
        The 'Genesis' Cycle: Checks if new Agents/Skills are needed.
        """
        self.log("🏗️ Entering Structural Evolution Phase...")
        
        # 1. Introspection
        caps = self.skills.list_capabilities()
        task = self.config.get('task_description', 'Unknown Task')
        
        prompt = f"""
        @system-architect
        Task: {task}
        Current Skills: {caps}
        
        Analyze the system bottlenecks. Do we need a NEW Agent or a NEW Python Skill?
        If yes, provide the filename and content.
        If no, reply 'NO_CHANGE'.
        """
        response = self.run_claude(prompt)
        
        if response and "NO_CHANGE" not in response:
            self.log("🆕 Architect proposed new structure. Implementing...", "info")
            # Logic to parse response and call self.skills.create_skill() would go here
            # For template simplicity, we just log it.
            self.log(f"Architect's Plan: {response[:100]}...", "debug")

    def knowledge_evolution(self):
        """
        The 'Learning' Cycle: Extracts lessons from the last run.
        """
        self.log("🧠 Entering Knowledge Consolidation Phase...")
        last_output = self.config['paths']['output_artifact']
        if os.path.exists(last_output):
            with open(last_output) as f:
                content = f.read()
            
            self.cortex.ingest(content[:500], "run_history") # Sample
            self.log("Knowledge Base Updated.", "info")

    def evolve(self):
        """The Main Evolutionary Loop"""
        self.log("🧬 Starting Evolution Cycle...")
        
        # Phase 1: Structural Check (Do we need new organs?)
        if self.config.get('enable_structural_evolution', True):
            self.structural_evolution()

        # Phase 2: Optimization (Tune existing organs)
        branch_name = f"evol/auto-{int(time.time())}"
        self.run_claude(f"git checkout -b {branch_name}")
        
        target = self.config['evolution']['target_agent']
        self.log(f"🔧 Mutating target: {target}")
        
        # ... (Mutation Logic same as before) ...
        self.run_claude(f"""
            @evolution-engineer
            Optimize '{target}' for better performance.
        """
        )
        
        # Phase 3: Validation
        cmd = self.config['evolution']['test_command']
        self.log(f"🧪 Running Test: {cmd}")
        self.run_claude(cmd)
        
        # Phase 4: Duel & Merge
        # ... (Duel Logic same as before) ...
        
        # Phase 5: Learn
        self.knowledge_evolution()

    def _setup_routes(self):
        @self.app.route('/')
        def index():
            return f"<h1>Darwin-OS: {self.app_name}</h1><pre id='logs'>Loading...</pre>"
        
        @self.app.route('/stream')
        def stream():
            def generate():
                while True:
                    try:
                        msg = self.log_queue.get(timeout=5)
                        yield f"data: {json.dumps(msg)}\n\n"
                    except Empty:
                        yield f"data: {json.dumps({'type':'ping'})}\n\n"
            return Response(generate(), mimetype="text/event-stream")

    def start(self):
        t = threading.Thread(target=self.app.run, kwargs={"port": 8080})
        t.start()
        self.log(f"Engine online at http://localhost:8080")
        
        while True:
            interval = self.config.get('cycle_interval', 3600)
            time.sleep(interval)
            if self.config.get('auto_evolve', False):
                self.evolve()