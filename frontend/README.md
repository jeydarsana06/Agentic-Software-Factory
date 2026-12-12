# Agentic Software Factory Frontend

A Streamlit frontend for the existing Agentic Software Factory backend.

## Prerequisites

Create a `.env` file in the project root with:

```text
GEMINI_API_KEY=your_api_key
```

The key is read by the existing backend configuration and is never displayed by the frontend.

## Install

From the project root:

```powershell
pip install -r requirements.txt
pip install -r frontend/requirements.txt
```

The first command installs the existing backend dependencies. The frontend command installs Streamlit and the environment loader used for local configuration.

## Launch

From the project root:

```powershell
streamlit run frontend/app.py
```

The frontend calls `SoftwareFactoryOrchestrator()` and `run_workflow(description)` from `orchestrator/workflow.py`.
