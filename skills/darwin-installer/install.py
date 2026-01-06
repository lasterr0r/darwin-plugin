import os
import sys
import shutil

def install_darwin_scaffold(app_name="my-evolutionary-app"):
    root_dir = os.getcwd()
    print(f"🚀 Initializing Darwin-OS for '{app_name}' in {root_dir}...")
    
    # Locate templates relative to this script
    # darwin-plugin/skills/darwin-installer/install.py -> ... -> darwin-plugin/resources/templates
    script_dir = os.path.dirname(os.path.abspath(__file__))
    plugin_root = os.path.abspath(os.path.join(script_dir, "../../.."))
    template_dir = os.path.join(plugin_root, "resources/templates")
    
    if not os.path.exists(template_dir):
        print(f"❌ Error: Template directory not found at {template_dir}")
        return

    # 1. Copy Core Framework (darwin/)
    target_darwin = os.path.join(root_dir, "darwin")
    if os.path.exists(target_darwin):
        print("⚠️ 'darwin/' directory already exists. Skipping core copy to prevent overwrite.")
    else:
        shutil.copytree(os.path.join(template_dir, "darwin"), target_darwin)
        print("✅ Installed Darwin Core Engine")

    # 2. Copy Domain Scaffold (domain/)
    target_domain = os.path.join(root_dir, "domain")
    if not os.path.exists(target_domain):
        shutil.copytree(os.path.join(template_dir, "domain"), target_domain)
        print("✅ Installed Domain Scaffold (Agents & Skills)")
    else:
        # Merge carefully if exists? For now, just skip or partial copy
        print("⚠️ 'domain/' exists. Skipping.")

    # 3. Create Config
    config_path = os.path.join(root_dir, "config.yaml")
    if not os.path.exists(config_path):
        config_content = f"""
app_name: \"{app_name}\" 
cycle_interval: 3600
auto_evolve: false

paths:
  agents: \"domain/agents\"
  knowledge: \"domain/knowledge\"
  baseline_artifact: \"data/output/baseline.txt\"
  output_artifact: \"data/output/latest.txt\"

evolution:
  target_agent: \"domain/agents/worker.md\"
  test_command: \"python3 domain/skills/run_task.py\"
  strategy: \"Feedback Loop\"

evaluation:
  rubric_path: \"evaluation/rubrics.md\"
"""
        with open(config_path, "w") as f:
            f.write(config_content)
        print("✅ Created config.yaml")

    # 4. Create Evaluation Folder
    os.makedirs(os.path.join(root_dir, "evaluation"), exist_ok=True)
    if not os.path.exists(os.path.join(root_dir, "evaluation/rubrics.md")):
        with open(os.path.join(root_dir, "evaluation/rubrics.md"), "w") as f:
            f.write("# Evaluation Rubrics\n\n1. Functional Correctness\n2. Efficiency\n")
        print("✅ Created default rubrics")

    # 5. Create Data Folder
    os.makedirs(os.path.join(root_dir, "data/output"), exist_ok=True)
    
    print("\n🎉 Darwin-OS initialized successfully!")
    print("👉 Next Steps:")
    print("1. Edit 'config.yaml' to define your task.")
    print("2. Define your Worker in 'domain/agents/worker.md'.")
    print("3. Run: python3 darwin/engine.py")

if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "my-evolutionary-app"
    install_darwin_scaffold(name)