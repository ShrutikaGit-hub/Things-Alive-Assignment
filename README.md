# Things Alive Assignment

A small FastAPI backend for smart-facility monitoring. It accepts a natural-language command, converts it into a structured action, validates it against a mock device registry, and executes valid actions using an in-memory rule store.

This is a backend-only project: no frontend, database, real devices, API key, or paid LLM is required.

## Setup and Run

Requirements: Python 3.11+

```powershell
cd Things_Alive_Assignment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
