# Darwin-OS Plugin

**Darwin-OS** is a meta-framework for building **Self-Evolving AI Applications**. This repository contains the **plugin** used to scaffold and initialize Darwin-OS projects. It serves as a factory, containing the templates and logic required to bootstrap the core engine (`darwin/`) and domain structure (`domain/`) in a user's project.

## 📂 Project Structure

### Plugin Components
*   `commands/`: Definitions for CLI commands exposed by this plugin (e.g., `init`).
*   `skills/`: Python scripts that implement the plugin's capabilities.
    *   `darwin-installer/`: Contains `install.py`, the script responsible for copying templates and generating the initial configuration.
*   `resources/templates/`: The blueprint for new Darwin-OS applications.
    *   `darwin/`: The core engine code (Evolution Loop, Judger, Knowledge Engine) that gets copied to the user's project.
    *   `domain/`: The scaffold for the user's specific application (Agents, Skills, Knowledge).
*   `.claude-plugin/`: Metadata defining the plugin identity.

## 🚀 Usage

### scaffolding a New App
To bootstrap a new Darwin-OS application in the current directory:

```bash
python3 skills/darwin-installer/install.py [app_name]
```

This command will:
1.  Copy the `darwin/` core engine from `resources/templates/`.
2.  Create the `domain/` directory structure.
3.  Generate a default `config.yaml` and evaluation rubrics.

## 🛠 Development Conventions

### Modifying the Darwin Engine
If you need to update the core logic of Darwin-OS (e.g., how the evolution loop works, or how the judge evaluates):
1.  **Edit the Templates**: Modify the files in `resources/templates/darwin/`.
2.  **Test**: Run the installer in a temporary directory to verify the changes are propagated correctly and the generated engine runs as expected.

### Updating the Installer
The installation logic is located in `skills/darwin-installer/install.py`. Modify this file to:
*   Change the default configuration (e.g., `config.yaml` generation).
*   Add new directories or files to the scaffold.
*   Update the "Next Steps" instructions printed to the user.

## 🧩 Key Files (Templates)
*   `resources/templates/darwin/engine.py`: The main orchestrator of the evolution loop.
*   `resources/templates/darwin/judger.py`: Implements the ELO-based comparison logic for evaluating mutations.
*   `resources/templates/domain/agents/*.md`: Default prompt templates for system agents (Worker, Architect, Engineer).
