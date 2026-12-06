# Sahulat Smart Support AI 🤖

An Agentic AI-powered customer support system for Sahulat that helps customers resolve booking-related queries, understand service policies, check booking information, and create support tickets through an intelligent conversational AI assistant.

## 🌟 Project Overview

Sahulat Smart Support AI combines an AI Agent, n8n workflow automation, Groq LLM, FastAPI backend, and a professionally designed Streamlit frontend to deliver an automated customer support experience.

The system allows customers to interact with an AI assistant, retrieve booking information, explore FAQs and policies, and request support ticket creation with customer confirmation.

The project features a modern dashboard that brings customer support operations and AI-powered assistance together in one interface.

## ✨ Key Features

- AI-powered conversational customer support.
- Multilingual responses based on customer language.
- FAQ and service policy lookup.
- Booking verification using booking IDs.
- Refund eligibility guidance based on service policies.
- Support ticket creation after customer confirmation.
- Conversation memory using n8n Simple Memory.
- Ticket management and status tracking.
- Interactive AI Assistant chat interface.
- Professional Streamlit dashboard with a clean, light-themed UI.
- REST API built with FastAPI.
- Docker-based backend deployment.

## 🖥️ Frontend Dashboard

The Streamlit frontend provides an interactive customer support experience with the following sections:

### 1. Overview Dashboard
- Professional dashboard interface.
- Support statistics and ticket overview.
- Quick access to important support features.
- Recent support activity.

### 2. AI Assistant
- Conversational AI support.
- Booking-related queries.
- FAQ and refund policy assistance.
- Customer support guidance.
- Support ticket creation through conversation.

### 3. Ticket Management
- View support tickets.
- Search tickets using booking or ticket information.
- Filter tickets by status.
- View ticket details, customer ID, booking ID, and issue description.

### 4. About & Technology
- Project introduction.
- Technology stack information.
- Overview of the system's capabilities.

## 🛠️ Technology Stack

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
| Programming Language | Python |

## 🏗️ System Architecture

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
    I --> J[Ticket Management Dashboard]
    J --> B
```

## 🚀 Main Capabilities

### 1. FAQ Lookup
Retrieves relevant information from Sahulat's FAQ and policy documents to answer customer questions.

### 2. Booking Lookup
Verifies booking IDs and retrieves available booking information, including service details, booking status, scheduled date, and provider ID.

### 3. Refund Policy Assistance
Explains refund eligibility and guides customers through the support process based on available policy information.

### 4. Support Ticket Creation
Creates support tickets after obtaining customer confirmation and returns the generated ticket ID and status.

### 5. AI Assistant
Uses an AI Agent with connected tools and conversation memory to provide conversational customer support.

### 6. Ticket Management
Displays support ticket records, supports searching and status filtering, and allows users to inspect ticket details.

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Backend health check |
| GET | `/faq/search?q=...` | Search FAQs |
| GET | `/bookings/{booking_id}` | Retrieve booking details |
| POST | `/tickets` | Create a support ticket |
| GET | `/tickets` | Retrieve support tickets |

Interactive API documentation is available at:

`http://localhost:8000/docs`

## 📁 Project Structure

```text
Sahulat-AI/
│
├── app/
│   └── main.py
│
├── data/
│   ├── bookings.csv
│   ├── customers.csv
│   ├── payments.csv
│   ├── providers.csv
│   ├── services.csv
│   └── sahulat_policies_faq.md
│
├── frontend/
│   └── streamlit_app.py
│
├── screenshots/
│
├── workflows/
│   └── sahulat_support_workflow.json
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/misbahs10/Sahulat-Smart-Support-AI.git
cd Sahulat-Smart-Support-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start FastAPI Backend

```bash
uvicorn app.main:app --reload --port 8000
```

API documentation:

`http://localhost:8000/docs`

### 5. Start Streamlit Frontend

Open another terminal:

```bash
streamlit run frontend/streamlit_app.py
```

Open the frontend:

`http://localhost:8501`

## 🐳 Run with Docker

Build and start the configured Docker services:

```bash
docker compose up --build -d
```

The configured backend is available at:

`http://localhost:8002`

Check running containers:

```bash
docker ps
```

## 🔄 n8n Workflow Setup

Import the workflow JSON from the `workflows/` directory into n8n.

Before running the workflow:

1. Configure Groq credentials in n8n.
2. Ensure the FastAPI backend is running and reachable.
3. Verify the HTTP Request tool URLs.
4. Configure the AI Agent and connected tools.
5. Publish the workflow and test the chat interface.

**Note:** API credentials are not included in the exported workflow. Localhost and Docker-specific URLs must be adjusted when running the project on another machine.

## 🧪 Testing & Validation

The project was tested using:

- FastAPI Swagger UI.
- Backend health endpoint.
- FAQ search.
- Booking lookup with valid booking IDs.
- Invalid booking ID handling.
- Refund policy assistance.
- Customer support queries.
- Support ticket creation after customer confirmation.
- Streamlit Overview Dashboard.
- AI Assistant conversation interface.
- Ticket Management and status filtering.
- n8n workflow execution.

### Sample Successful Ticket Creation

| Field | Result |
|---|---|
| Ticket ID | `TKT-5E71B2F8` |
| Customer ID | `C00746` |
| Booking ID | `B000002` |
| Status | Open |
| Issue | Refund request for booking B000002 |

This test demonstrates successful support ticket creation and database recording. It does not represent an actual refund transaction or completed refund processing.

## 🔮 Future Improvements

- User authentication and authorization.
- Production-grade database integration.
- Payment gateway integration.
- Automated refund processing with human approval controls.
- Live service provider availability integration.
- Cloud deployment and monitoring.
- Improved analytics and reporting.
- Enhanced multilingual support.

## 👩‍💻 Author

**Misbah Sajjad**

- GitHub: https://github.com/misbahs10
- LinkedIn: https://linkedin.com/in/misbahsajjad23

**Project:** Sahulat Smart Support AI — Agentic AI Hackathon