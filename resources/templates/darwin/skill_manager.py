import os
import importlib.util
import inspect
import json

class SkillManager:
    """
    Manages the lifecycle of 'Skills' (Python scripts) in the ecosystem.
    Allows the system to dynamically discover, load, and register new capabilities.
    """
    def __init__(self, skill_dir="domain/skills"):
        self.skill_dir = skill_dir
        self.skills = {}
        self.scan_skills()

    def scan_skills(self):
        """Scans the skill directory for valid Python modules."""
        self.skills = {}
        if not os.path.exists(self.skill_dir):
            os.makedirs(self.skill_dir)
            
        for filename in os.listdir(self.skill_dir):
            if filename.endswith(".py") and not filename.startswith("_"):
                self._load_skill(filename)

    def _load_skill(self, filename):
        name = filename[:-3]
        path = os.path.join(self.skill_dir, filename)
        
        try:
            spec = importlib.util.spec_from_file_location(name, path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # Introspect: Find functions decorated with @skill or just all public functions
            functions = []
            for func_name, func in inspect.getmembers(module, inspect.isfunction):
                if not func_name.startswith("_"):
                    functions.append({
                        "name": func_name,
                        "doc": inspect.getdoc(func) or "No description provided."
                    })
            
            self.skills[name] = {
                "path": path,
                "functions": functions
            }
        except Exception as e:
            print(f"Failed to load skill {name}: {e}")

    def list_capabilities(self):
        """Returns a JSON schema of all available skills for the Architect Agent."""
        return json.dumps(self.skills, indent=2)

    def create_skill(self, name, code):
        """Allows an Agent to programmatically create a new skill."""
        path = os.path.join(self.skill_dir, f"{name}.py")
        with open(path, "w") as f:
            f.write(code)
        self._load_skill(f"{name}.py")
        return f"Skill '{name}' created and loaded successfully."
