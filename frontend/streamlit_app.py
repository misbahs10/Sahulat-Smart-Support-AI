
import streamlit as st
import streamlit.components.v1 as components
import requests
from datetime import datetime

st.set_page_config(
    page_title="Sahulat AI | Smart Support",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded"
)

CHAT_URL = "http://localhost:5678/webhook/9f350038-89d5-400a-b8bf-2703d82b0b63/chat"
API_URL = "http://localhost:8002"


# -------------------- CUSTOM CSS --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 5%, #33206b 0%, transparent 35%),
        radial-gradient(ellipse at 90% 30%, #123d59 0%, transparent 35%),
        linear-gradient(135deg, #090d1c, #11152c 55%, #101b32);
    color: #f8f9ff;
}

/* GLOBAL TEXT VISIBILITY */
.stApp p,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6,
.stApp [data-testid="stMarkdownContainer"] {
    color: #f1f3ff;
}

/* Header */
[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17132e, #101a31);
    border-right: 1px solid #39345d;
}

[data-testid="stSidebar"] * {
    color: #eeeaff !important;
}

/* Main layout */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Hero */
.hero {
    padding: 35px;
    border-radius: 24px;
    background: linear-gradient(115deg, #5427a9, #3548a7 55%, #087e9c);
    border: 1px solid #8170d8;
    box-shadow: 0 15px 45px #00000045;
    margin-bottom: 25px;
}

.hero-tag {
    display: inline-block;
    background: #ffffff22;
    border: 1px solid #ffffff55;
    padding: 7px 14px;
    border-radius: 30px;
    font-size: 12px;
    letter-spacing: 1px;
    font-weight: 700;
    color: white !important;
}

.hero h1 {
    color: white !important;
    font-size: 38px;
    font-weight: 900;
    margin: 17px 0 8px;
}

.hero p {
    color: #e5e7ff !important;
    font-size: 15px;
    margin: 0;
}

.section-title {
    color: #ffffff !important;
    font-size: 23px;
    font-weight: 800;
    margin: 28px 0 5px;
}

.section-subtitle {
    color: #aebbd8 !important;
    font-size: 13px;
    margin-bottom: 18px;
}

/* Feature cards */
.feature-card {
    background: linear-gradient(145deg, #201d40, #172b46);
    border: 1px solid #41416c;
    border-radius: 18px;
    padding: 20px;
    min-height: 140px;
    box-shadow: 0 8px 25px #00000025;
    transition: all .25s ease;
}

.feature-card:hover {
    transform: translateY(-4px);
    border-color: #9b8aff;
}

.feature-icon {
    font-size: 28px;
    margin-bottom: 12px;
}

.feature-card h3 {
    color: #ffffff !important;
    font-size: 16px;
    margin: 0 0 7px;
}

.feature-card p {
    color: #b5c0dc !important;
    font-size: 12px;
    margin: 0;
}

/* Chat */
.chat-shell {
    background: linear-gradient(145deg, #201c40, #142b43);
    border: 1px solid #6556a1;
    border-radius: 22px;
    padding: 12px;
    box-shadow: 0 15px 40px #00000035;
}

/* Status */
.status-pill {
    display: inline-block;
    background: #123e39;
    color: #6df5c1 !important;
    border: 1px solid #267b68;
    padding: 6px 12px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
}

/* Ticket cards */
.ticket-card {
    background: linear-gradient(145deg, #201d40, #172b46);
    border: 1px solid #41416c;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 12px;
}

.ticket-id {
    color: #b9a8ff !important;
    font-weight: 800;
    font-size: 15px;
}

.ticket-info {
    color: #c4cce0 !important;
    font-size: 13px;
    margin-top: 8px;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: #211e40;
    border: 1px solid #46416e;
    padding: 15px;
    border-radius: 15px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] *,
[data-testid="stMetricDelta"] {
    color: #ffffff !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #201d40;
    border: 1px solid #51477f;
    border-radius: 14px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span {
    color: #ffffff !important;
}

[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p {
    color: #e1e6f8 !important;
}

/* Selectbox */
.stSelectbox label {
    color: #ffffff !important;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: #201e40;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #ffffff !important;
}

/* Dropdown popup */
[data-baseweb="popover"] *,
[role="listbox"] *,
[role="option"] {
    color: #ffffff !important;
    background-color: #201e40;
}

/* Alerts */
[data-testid="stAlert"] p {
    color: #ffffff !important;
}

/* Buttons */
.stButton button {
    border-radius: 12px;
    border: 1px solid #6654b7;
    background: linear-gradient(90deg, #7046cf, #4269c9);
    color: white !important;
    font-weight: 700;
}

.stButton button:hover {
    border-color: #b5a4ff;
    color: white !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #aebbd8 !important;
    font-size: 12px;
    padding: 30px 0 10px;
}

[data-testid="stCaptionContainer"] {
    color: #b9c5df !important;
}
</style>
""", unsafe_allow_html=True)


# -------------------- API HELPERS --------------------

def get_api_data(endpoint):
    try:
        response = requests.get(
            f"{API_URL}{endpoint}",
            timeout=5
        )
        response.raise_for_status()
        return response.json(), None

    except requests.RequestException as error:
        return None, str(error)


def get_tickets():
    data, error = get_api_data("/tickets")

    if error:
        return None, error

    return data.get("tickets", []), None


def clean_issue(issue):
    return str(issue).replace("noâshow", "no-show")


def format_date(value):
    try:
        date = datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )
        return date.strftime("%d %b %Y, %I:%M %p UTC")
    except (ValueError, AttributeError):
        return str(value)


# -------------------- SIDEBAR --------------------

with st.sidebar:
    st.markdown("# 🤝 Sahulat AI")
    st.markdown("##### SMART CUSTOMER SUPPORT")
    st.divider()

    st.markdown("### ✨ Navigation")

    page = st.radio(
        "Choose a section",
        [
            "Dashboard",
            "AI Assistant",
            "Ticket Tracking",
            "About"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### 🧩 Platform Features")
    st.markdown("""
    💬 AI-powered conversations

    📅 Booking assistance

    📚 FAQ & policy search

    🎫 Support ticket tracking

    🌐 Multilingual support
    """)

    st.divider()

    health, health_error = get_api_data("/health")

    if health and health.get("status") == "healthy":
        st.success("● Backend Connected")
    else:
        st.error("● Backend Offline")

    st.caption("Built with FastAPI • n8n • Groq")


# -------------------- HERO --------------------

st.markdown("""
<div class="hero">
    <span class="hero-tag">✦ AGENTIC AI CUSTOMER SUPPORT</span>
    <h1>Welcome to Sahulat AI 🤝</h1>
    <p>Your intelligent support companion. Get help with bookings,
    explore services, understand policies and manage support tickets
    — all through one conversation.</p>
</div>
""", unsafe_allow_html=True)


# -------------------- DASHBOARD --------------------

if page == "Dashboard":

    st.markdown(
        '<span class="status-pill">● SAHULAT AI PLATFORM</span>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Your Support Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Monitor your support activity and explore available services.</div>',
        unsafe_allow_html=True
    )

    tickets, error = get_tickets()

    if error:
        st.error(f"Unable to load ticket information: {error}")
    else:
        total = len(tickets)
        open_count = sum(
            1 for ticket in tickets
            if str(ticket.get("status", "")).lower() == "open"
        )
        closed_count = total - open_count

        c1, c2, c3 = st.columns(3)

        c1.metric("🎫 Total Tickets", total)
        c2.metric("🟡 Open Tickets", open_count)
        c3.metric("🟢 Other Status", closed_count)

    st.markdown(
        '<div class="section-title">Everything you need, in one place.</div>',
        unsafe_allow_html=True
    )

    cards = [
        ("💬", "AI Assistance", "Get instant answers to your questions."),
        ("📅", "Booking Help", "Find your booking and service details."),
        ("📚", "FAQs & Policies", "Understand services and refund policies."),
        ("🎫", "Support Tickets", "Track your submitted support tickets.")
    ]

    columns = st.columns(4)

    for col, card in zip(columns, cards):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{card[0]}</div>
                <h3>{card[1]}</h3>
                <p>{card[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">🕒 Recent Support Tickets</div>',
        unsafe_allow_html=True
    )

    if not error and tickets:
        for ticket in tickets[:3]:
            st.markdown(f"""
            <div class="ticket-card">
                <div class="ticket-id">{ticket.get("ticket_id", "N/A")}</div>
                <div class="ticket-info">
                    Booking: {ticket.get("booking_id", "N/A")} |
                    Status: {ticket.get("status", "Unknown")}<br><br>
                    {clean_issue(ticket.get("issue", ""))}
                </div>
            </div>
            """, unsafe_allow_html=True)

    elif not error:
        st.info("No support tickets have been created yet.")


# -------------------- AI ASSISTANT --------------------

elif page == "AI Assistant":

    st.markdown(
        '<div class="section-title">💜 Chat with your AI Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Ask about bookings, services, refund policies or support tickets. English and Urdu conversations are welcome.</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="chat-shell">', unsafe_allow_html=True)

    components.iframe(
        CHAT_URL,
        height=700,
        scrolling=True
    )

    st.markdown('</div>', unsafe_allow_html=True)


# -------------------- TICKET TRACKING --------------------

elif page == "Ticket Tracking":

    st.markdown(
        '<div class="section-title">🎫 Support Ticket Tracking</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">View your submitted support tickets and their current status.</div>',
        unsafe_allow_html=True
    )

    if st.button("🔄 Refresh Tickets"):
        st.rerun()

    tickets, error = get_tickets()

    if error:
        st.error(f"Could not retrieve tickets: {error}")

    elif not tickets:
        st.info("No support tickets found.")

    else:
        open_tickets = sum(
            1 for ticket in tickets
            if str(ticket.get("status", "")).lower() == "open"
        )

        col1, col2 = st.columns(2)
        col1.metric("Total Tickets", len(tickets))
        col2.metric("Open Tickets", open_tickets)

        st.divider()

        selected_status = st.selectbox(
            "Filter by status",
            ["All", "Open", "Closed"]
        )

        filtered_tickets = tickets

        if selected_status != "All":
            filtered_tickets = [
                ticket for ticket in tickets
                if str(ticket.get("status", "")).lower()
                == selected_status.lower()
            ]

        st.markdown(f"### Showing {len(filtered_tickets)} tickets")

        for ticket in filtered_tickets:
            status = str(ticket.get("status", "Unknown"))
            status_icon = "🟡" if status.lower() == "open" else "🟢"

            with st.expander(
                f"{status_icon} {ticket.get('ticket_id', 'N/A')} — {status}"
            ):
                st.markdown(f"**Ticket ID:** `{ticket.get('ticket_id', 'N/A')}`")
                st.markdown(f"**Customer ID:** {ticket.get('customer_id', 'N/A')}")
                st.markdown(f"**Booking ID:** {ticket.get('booking_id', 'N/A')}")
                st.markdown(f"**Status:** {status}")
                st.markdown(
                    f"**Created:** {format_date(ticket.get('created_at', ''))}"
                )

                st.markdown("**Issue:**")
                st.write(clean_issue(ticket.get("issue", "")))


# -------------------- ABOUT --------------------

elif page == "About":

    st.markdown(
        '<div class="section-title">About Sahulat AI</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    Sahulat Smart Support AI is an agentic customer support
    platform designed to simplify booking assistance and
    customer issue resolution.

    ### ⚙️ Technology Stack

    - **Frontend:** Streamlit
    - **Backend:** FastAPI
    - **AI Agent:** n8n AI Agent
    - **LLM:** Groq
    - **Database:** SQLite
    - **Tools:** Booking Lookup, FAQ Lookup and Ticket Creation

    ### 🚀 Key Capabilities

    - Intelligent customer conversations
    - Booking information retrieval
    - Refund policy lookup
    - User-confirmed support ticket creation
    - Persistent ticket storage and tracking
    - Multilingual customer assistance
    """)


# -------------------- FOOTER --------------------

st.markdown("""
<div class="footer">
    ✦ SAHULAT SMART SUPPORT AI ✦<br>
    Intelligent • Helpful • Multilingual<br><br>
    Agentic AI Hackathon Project | 2026
</div>
""", unsafe_allow_html=True)
