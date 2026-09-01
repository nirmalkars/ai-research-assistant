# Multi-Agent Research Assistant

A Multi-Agent AI application built using **LangGraph**, **LangChain**, **FastAPI**, and **Azure OpenAI**.

The application demonstrates Agentic AI by orchestrating multiple specialized AI agents that collaborate through a stateful workflow to generate structured and high-quality responses. The system uses Azure OpenAI for cloud-based LLM inference and FastAPI to expose the multi-agent workflow through REST APIs.

---

## Features

* Multi-Agent workflow using LangGraph
* Planner Agent for task planning
* Research Agent for generating research information
* Writer Agent for generating structured responses
* Reviewer Agent for reviewing and improving the final response
* Stateful workflow orchestration using LangGraph
* Prompt Engineering for specialized agent behavior
* Azure OpenAI integration for cloud-based LLM inference
* REST APIs built with FastAPI
* Pydantic request validation
* Interactive Swagger API documentation

---

## Architecture

```text
                    User Question
                          │
                          ▼
                    FastAPI API
                          │
                          ▼
                  LangGraph Workflow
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

Each agent uses Azure OpenAI through LangChain to perform its specialized task.

```text
Planner Agent  ──────┐
Research Agent ──────┤
Writer Agent ────────┼──► Azure OpenAI
Reviewer Agent ──────┘
```

---

## Workflow

```text
User Question
      │
      ▼
Planner Agent
      │
      ▼
Creates a Structured Plan
      │
      ▼
Research Agent
      │
      ▼
Generates Research Notes
      │
      ▼
Writer Agent
      │
      ▼
Creates Draft Response
      │
      ▼
Reviewer Agent
      │
      ▼
Reviews and Improves Response
      │
      ▼
Final Response
```

---

## Tech Stack

* Python 3.11
* FastAPI
* LangGraph
* LangChain
* Azure OpenAI
* Prompt Engineering
* REST APIs
* Pydantic
* Generative AI

---

## Project Structure

```text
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

## Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-research-assistant.git
cd ai-research-assistant
```

### Create Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Azure OpenAI Configuration

Create a `.env` file in the project root directory.

Add your Azure OpenAI configuration:

```env
AZURE_OPENAI_ENDPOINT=your_azure_openai_endpoint
AZURE_OPENAI_API_KEY=your_azure_openai_api_key
AZURE_OPENAI_API_VERSION=your_api_version
AZURE_OPENAI_DEPLOYMENT=your_model_deployment_name
```

Example `.env.example`:

```env
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_API_VERSION=
AZURE_OPENAI_DEPLOYMENT=
```

> Do not commit your `.env` file or Azure OpenAI credentials to GitHub.

Make sure `.gitignore` contains:

```text
.env
```

---

## Run the Application

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

## API Documentation

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### Research

**POST**

```text
/research
```

### Example Request

```json
{
  "question": "Explain LangGraph"
}
```

### Example Response

```json
{
  "plan": "...",
  "research": "...",
  "draft": "...",
  "reviewed_answer": "..."
}
```

---

# Agents

## Planner Agent

The Planner Agent analyzes the user's question and creates a structured plan that defines the steps required to generate a response.

## Research Agent

The Research Agent uses the generated plan to create relevant research notes and supporting information.

## Writer Agent

The Writer Agent uses the research output to generate a structured and detailed draft response.

## Reviewer Agent

The Reviewer Agent evaluates the generated response and improves grammar, readability, structure, and overall response quality before returning the final answer.

---

## Agentic AI Workflow

The application uses multiple specialized agents rather than relying on a single LLM call.

Each agent performs a specific responsibility:

```text
Planning
   ↓
Research
   ↓
Writing
   ↓
Review
```

LangGraph manages the flow of state and information between the agents, enabling a structured multi-agent workflow.

---

## Skills Demonstrated

* LangGraph
* Agentic AI
* Multi-Agent Systems
* LLM-based Applications
* Azure OpenAI Integration
* LangChain
* FastAPI
* REST API Development
* Prompt Engineering
* Stateful Workflows
* Agent Orchestration
* Cloud-based LLM Integration
* Pydantic Data Validation

---

## Security

Azure OpenAI credentials are managed using environment variables and are not included in the GitHub repository.

Never commit your Azure OpenAI API key.

Use:

```text
.env
```

for local credentials and:

```text
.env.example
```

to document the required environment variables.

---

## Project Evolution

The initial version of this project used Ollama with a locally hosted LLM. The application was later updated to integrate Azure OpenAI for cloud-based LLM inference while retaining the existing LangGraph, LangChain, FastAPI, and multi-agent workflow architecture.

---

## Author

**Sanket Nirmalkar**

GitHub: https://github.com/nirmalkars
