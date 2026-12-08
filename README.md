# Enterprise Knowledge & Agentic AI Assistant

An enterprise-grade AI assistant that combines **Retrieval-Augmented Generation (RAG), Agentic AI, Large Language Models (LLMs), and structured data analytics** to help employees interact with enterprise knowledge and business data using natural language.

Built using Python, LangChain, LangGraph, ChromaDB, Ollama, FastAPI, Streamlit, DuckDB, and Docker.

---

## Project Overview

The **Enterprise Knowledge & Agentic AI Assistant** is designed for a fictional organization, **Northstar Technologies**.

Organizations maintain large volumes of information across policy documents, employee records, IT tickets, procurement systems, customer support records, and security reports. Finding relevant information across these sources can be time-consuming.

This project addresses that challenge by building an AI-powered assistant that can:

- Retrieve relevant information from enterprise policy documents.
- Answer natural-language questions using a RAG pipeline.
- Interact with structured enterprise datasets.
- Execute data-related tools through an agentic workflow.
- Provide a unified interface for enterprise knowledge and data queries.

The application combines unstructured document retrieval with structured data analysis in a single assistant.

## Key Features

### 1. Enterprise Document Intelligence
- Supports PDF, DOCX, TXT, and CSV ingestion.
- Document preprocessing and text extraction.
- Text chunking for knowledge retrieval.
- Embedding generation using local embedding models.
- Vector storage using ChromaDB.

### 2. Retrieval-Augmented Generation (RAG)
- Semantic document retrieval.
- Context-aware question answering.
- Retrieval of relevant enterprise policy information.
- LLM integration for generating natural-language responses.

### 3. Agentic AI
- LangGraph-based agent workflow.
- Tool-calling capabilities.
- Multi-step task execution.
- Routing between knowledge retrieval and structured data operations.

### 4. Structured Data Intelligence
- DuckDB-powered analytical queries.
- Natural-language interaction with enterprise datasets.
- Employee, IT, procurement, customer support, and security data analysis.

### 5. Application and Deployment
- FastAPI backend.
- Streamlit user interface.
- Local LLM integration through Ollama.
- Docker containerization.
- Docker Compose for multi-service orchestration.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Framework | LangChain |
| Agentic AI | LangGraph |
| Retrieval-Augmented Generation | RAG |
| Embeddings | Ollama, nomic-embed-text |
| Local LLM | Ollama, Qwen3 4B |
| Vector Database | ChromaDB |
| Structured Data Analytics | DuckDB |
| Backend API | FastAPI |
| Frontend | Streamlit |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Data Processing | Pandas, NumPy |
| Version Control | Git, GitHub |

---

## System Architecture

The application brings together two primary information-processing workflows.

### 1. Unstructured Knowledge Pipeline

1. Enterprise documents are uploaded or collected.
2. Documents are extracted and preprocessed.
3. Text is divided into manageable chunks.
4. Embeddings are generated.
5. Embeddings and document metadata are stored in ChromaDB.
6. User questions are used to retrieve relevant document context.
7. Retrieved context is passed into the LLM response-generation workflow.

### 2. Structured Data Pipeline

1. Enterprise CSV datasets are loaded.
2. Data is accessed through the structured data engine.
3. User questions are interpreted by the agent.
4. Relevant analytical tools are selected.
5. DuckDB executes the structured queries.
6. Results are returned to the assistant.

### 3. Agentic Workflow

The agent connects the knowledge and structured-data capabilities through tool calling and workflow orchestration.

**High-level architecture:**

```text
                 User Question
                       |
                       v
                Streamlit UI
                       |
                       v
                  FastAPI
                       |
                       v
                LangGraph Agent
                       |
              +--------+--------+
              |                 |
              v                 v
        Knowledge Tool     Data Tools
              |                 |
              v                 v
           RAG Pipeline      DuckDB
              |                 |
              v                 v
           ChromaDB       Structured Data
              |                 |
              +--------+--------+
                       |
                       v
                 LLM Response
                       |
                       v
                 User Interface
```

---

## Enterprise Dataset

The project uses synthetic enterprise datasets representing different business departments.

**Total: 480,046 records across 8 datasets.**

| Dataset | Records |
|---|---:|
| Employees | 25,000 |
| IT Tickets | 100,000 |
| IT Assets | 50,000 |
| Purchase Orders | 50,000 |
| Approvals | 95,046 |
| Support Cases | 100,000 |
| Security Incidents | 10,000 |
| Customers | 50,000 |
| **Total** | **480,046** |

### Enterprise Knowledge Base

The knowledge base contains **15 synthetic enterprise policy documents**, maintained in both PDF and DOCX formats.

| Department | Policies |
|---|---:|
| Human Resources | 3 |
| IT | 3 |
| Security | 3 |
| Finance | 3 |
| Customer Success | 3 |
| **Total** | **15** |

These documents cover topics such as employee leave, remote work, onboarding, IT helpdesk priorities, account access, asset management, security incidents, procurement, expense reimbursement, vendor management, support SLAs, escalation, and customer data handling.

---

## Project Structure

```text
Enterprise-Knowledge-Agent/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   │   ├── hr/
│   │   ├── it/
│   │   ├── security/
│   │   ├── finance/
│   │   ├── customer_success/
│   │   ├── employees.csv
│   │   ├── it_tickets.csv
│   │   ├── it_assets.csv
│   │   ├── purchase_orders.csv
│   │   ├── approvals.csv
│   │   ├── support_cases.csv
│   │   ├── security_incidents.csv
│   │   ├── customers.csv
│   │   └── document_manifest.json
│   │
│   └── processed/
│
├── scripts/
│   ├── generate_enterprise_data.py
│   ├── generate_knowledge_documents.py
│   ├── ingest_knowledge_documents.py
│   ├── build_vector_store.py
│   └── ...
│
├── src/
│   └── enterprise_assistant/
│       ├── agent.py
│       ├── agent_tools.py
│       ├── api.py
│       ├── data_tools.py
│       └── rag.py
│
├── tests/
│   └── test_data_engine.py
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
```

*Generated processed data and the local vector database are excluded from version control and can be rebuilt.*

---

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.13
- Git
- Docker Desktop
- Ollama

### 1. Clone the Repository

```bash
git clone https://github.com/Ayush07-sys/Enterprise-Knowledge-Agent.git
```

```bash
cd Enterprise-Knowledge-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Ollama

Install Ollama and pull the required models:

```bash
ollama pull qwen3:4b
ollama pull nomic-embed-text
```

Start the Ollama service.

For Docker-based execution on Windows, the API container must be able to reach the Ollama service on the host.

### 5. Configure Environment Variables

Create a local `.env` file using `.env.example` as a reference.

Configure the required model provider and application settings. Keep API keys and credentials private.

### 6. Generate Enterprise Data and Documents

The repository includes scripts for generating the synthetic enterprise datasets and policy documents.

Run the relevant generation scripts from the project root when rebuilding the datasets.

### 7. Build the Knowledge Base

Run the document ingestion and vector-store generation scripts:

```bash
python scripts/ingest_knowledge_documents.py
```

```bash
python scripts/build_vector_store.py
```

### 8. Run with Docker Compose

Ensure Docker Desktop and Ollama are running.

```bash
docker compose up -d --build
```

Access the applications:

| Service | URL |
|---|---|
| Streamlit Application | http://localhost:8501 |
| FastAPI Backend | http://localhost:8000 |
| FastAPI Swagger Documentation | http://localhost:8000/docs |

To stop the services:

```bash
docker compose down
```

---

## Example Use Cases

### Enterprise Knowledge Queries

- What is the company's remote work policy?
- What is the employee leave policy?
- How should employees report a security incident?
- What is the IT ticket priority policy?

### Structured Data Queries

- How many employees are in the company?
- Show me the number of IT tickets by status.
- Analyze enterprise support cases.
- Explore procurement and approval records.

These examples illustrate the intended interaction patterns across the knowledge and structured-data components.

---

## Engineering Highlights

This project demonstrates practical implementation of:

- Large-scale synthetic enterprise data generation.
- Document ingestion and preprocessing.
- Embedding-based semantic retrieval.
- Vector database integration.
- Retrieval-Augmented Generation.
- Agentic workflow orchestration.
- LLM tool calling.
- Structured analytical querying.
- API development.
- Interactive application development.
- Containerized deployment.

---

## Future Improvements

- Hybrid search combining semantic and keyword retrieval.
- Advanced reranking strategies.
- RAG evaluation using RAGAS.
- Additional hallucination mitigation and guardrails.
- Expanded agentic workflows and enterprise integrations.
- Performance optimization and scalable deployment.
- Automated evaluation and monitoring.

---

## Repository

**GitHub:** https://github.com/Ayush07-sys/Enterprise-Knowledge-Agent

---

## Disclaimer

Northstar Technologies is a fictional organization. All enterprise datasets and policy documents included in this project are synthetic and created for demonstration, development, and educational purposes.

---

## Author

**Ayush Kumar**

B.Tech – Artificial Intelligence and Data Science

Interested in Machine Learning, Data Science, Generative AI, Agentic AI, and Retrieval-Augmented Generation.
