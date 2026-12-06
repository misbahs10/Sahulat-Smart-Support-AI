# Sahulat Smart Support AI

An Agentic AI-powered customer support system for Sahulat that helps customers resolve booking-related queries, understand service policies, and create support tickets through a conversational AI assistant.

## Project Overview

Sahulat Smart Support AI combines an AI Agent, n8n workflow automation, Groq LLM, FastAPI backend, and Streamlit frontend to provide an automated customer support experience.

## Key Features

- AI-powered conversational customer support.
- Multilingual responses based on the customer's language.
- FAQ and policy lookup.
- Booking verification using booking IDs.
- Support ticket creation after customer confirmation.
- Conversation memory using n8n Simple Memory.
- Ticket tracking dashboard.
- REST API built with FastAPI.
- Docker-based backend deployment.

## Technology Stack

| Component | Technology |
|---|---|
| AI Agent | n8n AI Agent |
| LLM | Groq – openai/gpt-oss-20b |
| Backend | FastAPI |
| Frontend | Streamlit |
| Automation | n8n |
| Database | SQLite |
| Data Sources | CSV, JSON, Markdown |
| Containerization | Docker, Docker Compose |

## System Architecture

```mermaid
flowchart TD
    A[Customer] --> B[Streamlit Frontend]
    B --> C[n8n AI Agent]
    C --> D[Groq Chat Model]
    C --> E[Simple Memory]
    C --> F[FastAPI Backend]
    F --> G[FAQ and Policy Data]
    F --> H[Booking Data]
    F --> I[SQLite Ticket Database]
    I --> J[Ticket Tracking]
```

## Main Capabilities

### 1. FAQ Lookup
Retrieves relevant information from Sahulat's FAQ and policy document.

### 2. Booking Lookup
Checks booking details using the booking ID and retrieves available booking information.

### 3. Support Ticket Creation
Creates a support ticket after the customer confirms the request.

### 4. AI Assistant
Provides conversational support and uses connected tools to answer customer queries.

### 5. Ticket Tracking
Displays ticket records and their statuses through the Streamlit dashboard.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Backend health check |
| GET | `/faq/search?q=...` | Search FAQs |
| GET | `/bookings/{booking_id}` | Retrieve booking details |
| POST | `/tickets` | Create a support ticket |
| GET | `/tickets` | Retrieve support tickets |

Interactive API documentation is available at `/docs`.

## Project Structure

```text
Sahulat-AI/
├── app/
│   └── main.py
├── data/
│   ├── bookings.csv
│   ├── customers.csv
│   ├── payments.csv
│   ├── providers.csv
│   ├── services.csv
│   └── sahulat_policies_faq.md
├── frontend/
│   └── streamlit_app.py
├── screenshots/
├── workflows/
│   └── sahulat_support_workflow.json
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/misbahs10/Sahulat-Smart-Support-AI.git
cd Sahulat-Smart-Support-AI
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start FastAPI

```bash
uvicorn app.main:app --reload --port 8000
```

API documentation:

```text
http://localhost:8000/docs
```

### 5. Start Streamlit

Open another terminal:

```bash
streamlit run frontend/streamlit_app.py
```

## Run with Docker

```bash
docker compose up --build -d
```

The configured backend is available at:

```text
http://localhost:8002
```

## n8n Workflow Setup

Import the workflow JSON from the `workflows/` directory into n8n.

Before running the workflow:

1. Configure your Groq credentials in n8n.
2. Ensure the FastAPI backend is running and reachable.
3. Verify the HTTP Request tool URLs.
4. Publish the workflow and test the chat interface.

Do not include API keys or credentials in the exported workflow.

## Testing

The project was tested using:

- FastAPI Swagger UI.
- Backend health endpoint.
- FAQ search.
- Booking lookup.
- Support ticket creation.
- Streamlit dashboard.
- AI Assistant chat.
- Ticket tracking.

A test-environment demonstration successfully created support ticket `TKT-658CC2DD` with status `Open`. This confirms ticket creation, not actual refund processing.

## Future Improvements

- User authentication and authorization.
- Production-grade database integration.
- Payment gateway integration.
- Automated refund processing with approval controls.
- Cloud deployment and monitoring.
- Improved analytics and reporting.

## Author

**Misbah Sajjad**

GitHub: https://github.com/misbahs10

LinkedIn: https://linkedin.com/in/misbahsajjad23

**Project:** Sahulat Smart Support AI — Agentic AI Hackathon
