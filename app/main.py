
import csv
import sqlite3
import uuid
from pathlib import Path
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

# --------------------------------------------------
# Paths and configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

BOOKINGS_FILE = DATA_DIR / "bookings.csv"
CUSTOMERS_FILE = DATA_DIR / "customers.csv"
FAQ_FILE = DATA_DIR / "sahulat_policies_faq.md"

DATABASE_FILE = BASE_DIR / "tickets.db"

app = FastAPI(
    title="Sahulat Smart Support AI API",
    description="Backend API for Sahulat AI Customer Support Agent",
    version="1.0.0"
)

# --------------------------------------------------
# Database
# --------------------------------------------------

def get_connection():
    return sqlite3.connect(DATABASE_FILE)

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS support_tickets (
                ticket_id TEXT PRIMARY KEY,
                customer_id TEXT,
                booking_id TEXT,
                issue TEXT NOT NULL,
                language TEXT,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        conn.commit()

initialize_database()

# --------------------------------------------------
# CSV helper
# --------------------------------------------------

def read_csv_file(file_path: Path):
    if not file_path.exists():
        raise HTTPException(
            status_code=500,
            detail=f"Dataset file not found: {file_path.name}"
        )

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

# --------------------------------------------------
# Health check
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Sahulat Smart Support AI API is running",
        "status": "healthy"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "database": DATABASE_FILE.exists(),
        "faq_file": FAQ_FILE.exists(),
        "bookings_file": BOOKINGS_FILE.exists()
    }

# --------------------------------------------------
# Tool 1: FAQ Search
# --------------------------------------------------

@app.get("/faq/search")
def search_faq(q: str = Query(..., min_length=2)):
    if not FAQ_FILE.exists():
        raise HTTPException(
            status_code=500,
            detail="FAQ file not found"
        )

    content = FAQ_FILE.read_text(encoding="utf-8-sig")

    sections = content.split("\n## ")
    query_words = set(q.lower().split())

    results = []

    for section in sections:
        lines = section.strip().splitlines()

        if not lines:
            continue

        title = lines[0].replace("#", "").strip()
        body = "\n".join(lines[1:]).strip()

        searchable_text = f"{title} {body}".lower()

        score = sum(
            1 for word in query_words
            if word in searchable_text
        )

        if score > 0:
            results.append({
                "section": title,
                "content": body,
                "relevance_score": score
            })

    results.sort(
        key=lambda item: item["relevance_score"],
        reverse=True
    )

    return {
        "query": q,
        "found": len(results) > 0,
        "results": results[:3]
    }

# --------------------------------------------------
# Tool 2: Booking Lookup
# --------------------------------------------------

@app.get("/bookings/{booking_id}")
def get_booking(booking_id: str):

    bookings = read_csv_file(BOOKINGS_FILE)

    for booking in bookings:
        if booking["booking_id"].strip().upper() == booking_id.strip().upper():

            return {
                "found": True,
                "booking": booking
            }

    raise HTTPException(
        status_code=404,
        detail=f"Booking {booking_id} not found"
    )

# --------------------------------------------------
# Tool 3: Create Support Ticket
# --------------------------------------------------

class TicketRequest(BaseModel):
    customer_id: str | None = None
    booking_id: str | None = None
    issue: str = Field(min_length=5, max_length=2000)
    language: str = "English"

@app.post("/tickets")
def create_ticket(ticket: TicketRequest):

    if ticket.customer_id:
        customers = read_csv_file(CUSTOMERS_FILE)

        customer_exists = any(
            row["customer_id"].strip().upper()
            == ticket.customer_id.strip().upper()
            for row in customers
        )

        if not customer_exists:
            raise HTTPException(
                status_code=404,
                detail="Customer ID not found"
            )

    if ticket.booking_id:
        bookings = read_csv_file(BOOKINGS_FILE)

        booking = next(
            (
                row for row in bookings
                if row["booking_id"].strip().upper()
                == ticket.booking_id.strip().upper()
            ),
            None
        )

        if booking is None:
            raise HTTPException(
                status_code=404,
                detail="Booking ID not found"
            )

        if (
            ticket.customer_id
            and booking["customer_id"].strip().upper()
            != ticket.customer_id.strip().upper()
        ):
            raise HTTPException(
                status_code=400,
                detail="Booking does not belong to this customer"
            )

    ticket_id = f"TKT-{uuid.uuid4().hex[:8].upper()}"
    created_at = datetime.now(timezone.utc).isoformat()

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO support_tickets
            (ticket_id, customer_id, booking_id, issue, language, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                ticket_id,
                ticket.customer_id,
                ticket.booking_id,
                ticket.issue,
                ticket.language,
                "Open",
                created_at
            )
        )
        conn.commit()

    return {
        "success": True,
        "message": "Support ticket created successfully",
        "ticket": {
            "ticket_id": ticket_id,
            "customer_id": ticket.customer_id,
            "booking_id": ticket.booking_id,
            "issue": ticket.issue,
            "language": ticket.language,
            "status": "Open",
            "created_at": created_at
        }
    }

# --------------------------------------------------
# View saved tickets
# --------------------------------------------------

@app.get("/tickets")
def get_tickets():

    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute(
            "SELECT * FROM support_tickets ORDER BY created_at DESC"
        ).fetchall()

    return {
        "total_tickets": len(rows),
        "tickets": [dict(row) for row in rows]
    }