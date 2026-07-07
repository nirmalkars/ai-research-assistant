# Multi-Agent Research Assistant

A Multi-Agent AI application built with **LangGraph**, **LangChain**, **FastAPI**, and **Ollama**. The application demonstrates Agentic AI by orchestrating multiple AI agents that collaborate to generate structured and high-quality responses.

---

# Features

- Multi-Agent Workflow using LangGraph
- Planner Agent
- Research Agent
- Writer Agent
- Reviewer Agent
- FastAPI REST APIs
- Local LLM using Ollama
- Prompt Engineering
- Interactive Swagger Documentation

---

# Architecture

```
                User Question
                      │
                      ▼
              Planner Agent
                      │
                      ▼
             Research Agent
                      │
                      ▼
               Writer Agent
                      │
                      ▼
             Reviewer Agent
                      │
                      ▼
               Final Response
```

---

# Tech Stack

- Python 3.11
- FastAPI
- LangGraph
- LangChain
- Ollama
- Prompt Engineering
- REST APIs
- Pydantic

---

# Project Structure

```
ai-research-assistant/

│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── graph.py
│   ├── llm.py
│   ├── main.py
│   ├── models.py
│   ├── prompts.py
│   └── routes.py
│
├── tests/
│
├── requirements.txt
├── Dockerfile
├── README.md
├── .env.example
└── .gitignore
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-research-assistant.git

cd ai-research-assistant
```

Create virtual environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Ollama

https://ollama.com/download

Pull model

```bash
ollama pull llama3.2
```

Run FastAPI

```bash
uvicorn app.main:app --reload
```

---

# API Documentation

Open

```
http://127.0.0.1:8000/docs
```

---

# API Endpoint

## POST

```
/research
```

Example Request

```json
{
  "question":"Explain LangGraph"
}
```

Example Response

```json
{
  "plan":"...",
  "research":"...",
  "draft":"...",
  "reviewed_answer":"..."
}
```

---

# Agents

## Planner Agent

Creates a structured plan for solving the user's query.

---

## Research Agent

Generates research notes based on the planner's output.

---

## Writer Agent

Produces a detailed response using the research notes.

---

## Reviewer Agent

Improves grammar, readability, and overall quality before returning the final answer.

---

# Skills Demonstrated

- LangGraph
- Agentic AI
- Multi-Agent Systems
- LangChain
- FastAPI
- REST APIs
- Prompt Engineering
- Local LLM Integration
- StateGraph Workflow

---



# Author

**Sanket Nirmalkar**

GitHub: https://github.com/nirmalkars