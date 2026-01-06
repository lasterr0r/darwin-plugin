# Darwin-OS Plugin for Claude Code

**Version 0.2.0 (Evolutionary Genesis Edition)**

Darwin-OS is a general-purpose meta-framework for building **Self-Evolving AI Applications**. Unlike static agent frameworks, Darwin-OS treats its own code, prompts, and knowledge base as malleable data that optimizes itself over time.

## 🌟 Core Philosophy
1.  **Code is Life**: The system can rewrite its own agents and python skills.
2.  **Evaluation is King**: Evolution requires a strong signal. We use a "Council of Judges" (ELO-based) to ensure strictly monotonic improvement.
3.  **Knowledge First**: A "Cortex" subsystem actively learns from every run, turning experience into structured assets.

## 🏗 Architecture

The framework is split into the **Kernel** (Darwin) and the **Domain** (Your App).

```text
my-app/
├── darwin/                 # THE KERNEL (Generic)
│   ├── engine.py           # Orchestrator (Evolution Loop)
│   ├── judger.py           # ELO Rating & Comparison Logic
│   ├── skill_manager.py    # Dynamic Python Skill Loader
│   └── knowledge_engine.py # The Cortex (Ingest/Digest/Index)
├── domain/                 # YOUR APPLICATION (Specific)
│   ├── agents/             # Prompts (Worker, Architect, etc.)
│   ├── skills/             # Python Tools (your_tool.py)
│   └── knowledge/          # Learned Facts & Index
└── config.yaml             # Configuration
```

## 🧩 Components

### 1. The Trinity of Agents
-   `@worker`: The doer (defined by you).
-   `@evolution-engineer`: The optimizer. Takes feedback and rewrites the Worker.
-   `@system-architect`: The creator. Can define *new* agents or skills if the task requires it.

### 2. The Engine Loop
1.  **Structural Check**: Architect decides if we need new organs (Agents/Skills).
2.  **Mutation**: Engineer forks a branch and optimizes a specific component.
3.  **Validation**: Run the task.
4.  **The Duel**: Judge compares the new output vs baseline (Blind A/B Test).
5.  **Merge/Rollback**: Winner takes all. ELO updated.
6.  **Learning**: Cortex absorbs the result into the Knowledge Base.

## 🚀 Getting Started

### Prerequisites
-   **Python 3.8+**
-   **Git** (Initialized in your project root)

### Installation
1.  Place this `darwin-plugin` folder in your Claude Code extensions directory.
2.  Run the initialization command:

```bash
/darwin:init
```

3.  Configure your app in `config.yaml`:
    -   Define your `test_command` (How do we know if it works?).
    -   Define your `rubric_path` (How do we judge success?).

### Usage
Start the engine in a separate terminal:
```bash
python3 darwin/engine.py
```
Open `http://localhost:8080` to watch the evolution dashboard.

## 🛠 Developing Skills
To add a new capability (e.g., `web_scraper`), simply drop a `.py` file into `domain/skills/`. The `SkillManager` will automatically detect and register it for the Agents to use.

## ⚖️ Evaluation
The system uses an **ELO Rating** system.
-   **Win**: +Rating (The change is merged).
-   **Loss**: -Rating (The change is discarded).
-   **Draw**: No change.

This ensures that the "Main Branch" always represents the *best known configuration* of your AI system.