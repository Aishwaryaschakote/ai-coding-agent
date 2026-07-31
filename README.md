# AI Coding Agent

This project was developed as part of the ConversAI Labs Software Developer assignment.

The AI agent is built using **Python** and **Google Gemini**. It understands an existing Node.js project, identifies the relevant files, generates an execution plan, updates the codebase, and provides a summary of the implemented changes.

---

# Architecture

The project contains three main Python modules.

- `agent.py` - Main entry point that controls the complete workflow.
- `explorer.py` - Scans the repository and reads the project files.
- `llm.py` - Communicates with the Gemini API for repository analysis and code generation.

The target application is the provided Node.js Notes application inside the `target_repo` folder.

---

# Agent Workflow

The agent follows these steps:

1. Scan the repository.
2. Read the project files.
3. Send the repository information and user request to Gemini.
4. Identify the relevant files automatically.
5. Generate an execution plan.
6. Generate updated source code.
7. Write the updated files back to the repository.
8. Display a summary of the changes.

---

# Repository Exploration

The repository is explored automatically using Python.

The explorer:

- Recursively scans the project folder.
- Ignores unnecessary folders like `venv`, `__pycache__`, and `.git`.
- Reads the contents of the source files.
- Builds a repository summary which is later sent to Gemini.

Based on the user request, the AI identifies only the files that need modification instead of modifying the entire project.

---

# Features Implemented

For the given requirement:

> Improve the application so users can better organise and search their notes.

The agent implemented:

- Added support for note tags.
- Search notes by title.
- Search notes by content.
- Search notes by tags.
- Updated CRUD operations to support tags.
- Generated a summary of the implemented changes.

---

# Assumptions and Trade-offs

To keep the solution simple and complete it within the assignment time, I made the following decisions:

- Used Google Gemini 2.5 Flash for repository understanding and code generation.
- The agent rewrites the complete contents of the selected files instead of generating patches.
- Focused only on the files identified as relevant by the AI.
- Preserved the existing application functionality while adding the new features.

---

# Technologies Used

- Python 3.11+
- Google Gemini API
- Rich
- python-dotenv

---

# How to Run

## 1. Clone the repository

```bash
git clone <your-repository-url>
cd ai-coding-agent
```

## 2. Create a virtual environment

```bash
python -m venv venv
```

## 3. Activate the environment

Windows

```bash
venv\Scripts\activate
```

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 5. Add your Gemini API Key

Create a `.env` file.

```text
GEMINI_API_KEY=your_api_key_here
```

## 6. Run the agent

```bash
python agent.py
```

---

# Sample Workflow

```text
Explore Repository
        ↓
Read Project Files
        ↓
Analyze Repository
        ↓
Identify Relevant Files
        ↓
Generate Execution Plan
        ↓
Generate Updated Code
        ↓
Write Updated Files
        ↓
Display Summary
```

---

# Future Improvements

- Retry automatically when the LLM service is temporarily unavailable.
- Support larger repositories.
- Generate patch-based updates instead of rewriting complete files.
- Add support for multiple programming languages.