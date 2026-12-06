import html
from datetime import datetime

import requests
import streamlit as st
import streamlit.components.v1 as components

# ============================================================
# SAHULAT AI | SMART CUSTOMER SUPPORT
# Frontend redesign. Existing FastAPI and n8n integrations kept.
# ============================================================

st.set_page_config(
    page_title="Sahulat AI | Smart Support",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_URL = "http://localhost:8002"
N8N_CHAT_URL = (
    "http://localhost:5678/webhook/"
    "9f350038-89d5-400a-b8bf-2703d82b0b63/chat"
)
GITHUB_URL = "https://github.com/misbahs10/Sahulat-Smart-Support-AI"

# ----------------------------- CSS -----------------------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {
  --page: #f7faf8;
  --surface: #ffffff;
  --ink: #24352f;
  --muted: #75847d;
  --line: #e6eee9;
  --green: #27866b;
  --green-dark: #17684f;
  --mint: #e8f5ee;
  --mint-2: #f1f8f4;
  --lavender: #f0edfb;
  --lavender-ink: #7466b0;
  --peach: #fff1e8;
  --shadow: 0 10px 32px rgba(38, 77, 60, .055);
}
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: var(--page); color: var(--ink); }
[data-testid="stHeader"] { background: rgba(247,250,248,.92); }
[data-testid="stSidebar"] { background: #fff; border-right: 1px solid var(--line); }
[data-testid="stSidebar"] > div { padding-top: 1.2rem; }
.block-container { max-width: 1480px; padding-top: 1.55rem; padding-bottom: 2.5rem; }
h1,h2,h3,h4 { color: var(--ink) !important; font-family: 'Manrope', sans-serif !important; letter-spacing: -.35px; }
p, label, li { color: #596b62; }
[data-testid="stMarkdownContainer"] p { line-height: 1.65; }

/* Sidebar brand and navigation */
.brand-wrap { padding: 10px 8px 20px; }
.brand-row { display:flex; align-items:center; gap:12px; }
.brand-mark { width:48px; height:48px; display:flex; align-items:center; justify-content:center; border-radius:16px; background:linear-gradient(145deg,#dff2e7,#e8f0fb); font-size:25px; }
.brand-title { font-family:'Manrope',sans-serif; color:#244337; font-size:22px; font-weight:800; line-height:1.1; }
.brand-sub { color:#829188; font-size:9px; font-weight:800; letter-spacing:1.5px; margin-top:5px; }
.sidebar-note { background:linear-gradient(135deg,#eef8f1,#f3f0fb); border:1px solid #e5eee8; border-radius:17px; padding:16px; margin-top:18px; }
.sidebar-note-title { color:#28684f; font-weight:800; font-size:13px; }
.sidebar-note-copy { color:#78877f; font-size:11px; line-height:1.7; margin-top:6px; }
.sidebar-foot { color:#9aa69f; font-size:9px; font-weight:700; letter-spacing:1px; padding:22px 4px 5px; }

/* Top bar and hero */
.topline { display:flex; justify-content:space-between; align-items:center; gap:12px; margin:0 0 18px; }
.eyebrow { color:#39866b; font-size:10px; font-weight:800; letter-spacing:1.6px; text-transform:uppercase; }
.top-title { font-family:'Manrope',sans-serif; font-size:23px; font-weight:800; color:#294238; margin-top:3px; }
.top-pill { display:inline-block; background:#e8f5ee; color:#267453; border:1px solid #d9ecdf; border-radius:30px; padding:8px 13px; font-size:10px; font-weight:800; white-space:nowrap; }
.hero { position:relative; overflow:hidden; background:linear-gradient(112deg,#e3f3e9 0%,#edf6f0 48%,#f0edfb 100%); border:1px solid #dfebe3; border-radius:25px; padding:34px 36px; margin:5px 0 26px; }
.hero:after { content:'✦'; position:absolute; right:55px; top:14px; font-size:100px; line-height:1; color:rgba(255,255,255,.55); transform:rotate(12deg); }
.hero-tag { display:inline-block; background:rgba(255,255,255,.82); border:1px solid #dcebe1; color:#43836a; padding:7px 12px; border-radius:30px; font-size:9px; font-weight:800; letter-spacing:1.25px; }
.hero-title { color:#29463a; font-family:'Manrope',sans-serif; font-size:clamp(27px,3vw,39px); line-height:1.18; font-weight:800; margin:17px 0 10px; max-width:720px; }
.hero-copy { color:#60756a; font-size:13px; line-height:1.85; max-width:690px; margin:0; }
.hero-foot { color:#4b8268; font-size:10px; font-weight:700; margin-top:19px; letter-spacing:.2px; }

/* Sections and cards */
.section-head { display:flex; align-items:flex-end; justify-content:space-between; gap:12px; margin:25px 0 14px; }
.section-title { color:#2b4036; font-family:'Manrope',sans-serif; font-size:19px; font-weight:800; }
.section-sub { color:#89968f; font-size:11px; margin-top:3px; }
.metric-card { background:#fff; border:1px solid var(--line); border-radius:19px; padding:19px 20px; min-height:132px; box-shadow:var(--shadow); }
.metric-top { display:flex; justify-content:space-between; align-items:center; }
.metric-icon { width:39px; height:39px; display:flex; align-items:center; justify-content:center; border-radius:13px; font-size:19px; }
.metric-label { color:#849189; font-size:11px; font-weight:700; margin-top:14px; }
.metric-value { color:#294238; font-family:'Manrope',sans-serif; font-size:30px; font-weight:800; margin-top:1px; }
.metric-hint { color:#9aa59f; font-size:9px; margin-top:1px; }
.feature-card { background:#fff; border:1px solid var(--line); border-radius:18px; padding:19px; min-height:165px; box-shadow:var(--shadow); transition:transform .18s ease, box-shadow .18s ease; }
.feature-card:hover { transform:translateY(-3px); box-shadow:0 14px 34px rgba(38,77,60,.09); }
.feature-icon { width:43px; height:43px; display:flex; align-items:center; justify-content:center; border-radius:14px; font-size:21px; margin-bottom:13px; }
.feature-title { color:#30483d; font-size:13px; font-weight:800; margin-bottom:6px; }
.feature-copy { color:#829087; font-size:10px; line-height:1.7; }
.panel { background:#fff; border:1px solid var(--line); border-radius:19px; padding:19px 20px; box-shadow:var(--shadow); }
.panel-title { color:#30483d; font-size:13px; font-weight:800; margin-bottom:4px; }
.panel-sub { color:#8a9790; font-size:10px; margin-bottom:14px; }
.ticket-card { background:#fff; border:1px solid var(--line); border-radius:16px; padding:16px 18px; margin:0 0 11px; box-shadow:0 5px 18px rgba(38,77,60,.035); }
.ticket-id { color:#39866b; font-size:12px; font-weight:800; }
.ticket-meta { color:#929e97; font-size:10px; margin-top:7px; }
.ticket-issue { color:#596b62; font-size:11px; line-height:1.7; margin-top:10px; overflow-wrap:anywhere; }
.status-open { background:#fff3dc; color:#9a6b1e; border-radius:30px; padding:5px 10px; font-size:9px; font-weight:800; }
.status-other { background:#e8f5ee; color:#287653; border-radius:30px; padding:5px 10px; font-size:9px; font-weight:800; }
.status-banner { background:#eaf6ee; border:1px solid #d9ecdf; color:#287653; border-radius:13px; padding:12px 15px; font-size:11px; font-weight:700; }
.info-strip { background:#f1effa; border:1px solid #e7e2f6; color:#7166a3; border-radius:13px; padding:12px 15px; font-size:11px; line-height:1.7; }
.footer { text-align:center; color:#9aa69f; font-size:9px; line-height:2; padding:34px 0 8px; letter-spacing:.3px; }

/* Streamlit controls */
.stButton > button { background:#27866b; color:white; border:1px solid #27866b; border-radius:11px; font-weight:700; min-height:40px; transition:all .18s ease; }
.stButton > button:hover { background:#17684f; border-color:#17684f; color:white; }
.stTextInput input,.stTextArea textarea,.stSelectbox [data-baseweb="select"] { background:#fff; border:1px solid #dfe9e2; border-radius:10px; color:#294238; }
[data-testid="stExpander"] { background:#fff; border:1px solid var(--line); border-radius:13px; }
[data-testid="stMetric"] { background:#fff; border:1px solid var(--line); border-radius:15px; padding:13px; }
[data-testid="stRadio"] label { color:#52665b; font-weight:600; }
hr { border-color:var(--line); }
@media (max-width: 800px) {
  .hero { padding:25px 22px; }
  .hero:after { right:15px; font-size:65px; }
  .top-title { font-size:19px; }
}
</style>
""",
    unsafe_allow_html=True,
)

# ----------------------------- API HELPERS -----------------------------
@st.cache_data(ttl=5)
def get_tickets():
    response = requests.get(f"{API_URL}/tickets", timeout=10)
    response.raise_for_status()
    data = response.json()
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        items = data.get("tickets", data.get("data", []))
        return items if isinstance(items, list) else []
    return []


@st.cache_data(ttl=10)
def get_api_health():
    response = requests.get(f"{API_URL}/health", timeout=5)
    response.raise_for_status()
    return response.json()


def refresh_dashboard_data():
    """Clear cached API responses before Streamlit reruns the page."""
    get_tickets.clear()
    get_api_health.clear()


def safe_value(item, *keys, default="N/A"):
    for key in keys:
        value = item.get(key)
        if value is not None:
            return str(value)
    return default


def render_ticket(ticket):
    ticket_id = html.escape(safe_value(ticket, "ticket_id", "id"))
    booking_id = html.escape(safe_value(ticket, "booking_id"))
    status = safe_value(ticket, "status", default="Open")
    status_class = "status-open" if status.lower() == "open" else "status-other"
    issue = html.escape(safe_value(ticket, "issue", "description"))
    created = html.escape(safe_value(ticket, "created_at", "created"))
    st.markdown(
        f"""
        <div class="ticket-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;">
            <span class="ticket-id">{ticket_id}</span>
            <span class="{status_class}">{html.escape(status.upper())}</span>
          </div>
          <div class="ticket-meta">Booking: {booking_id} &nbsp; · &nbsp; Created: {created}</div>
          <div class="ticket-issue">{issue}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_heading(title, subtitle=""):
    st.markdown(
        f'<div class="section-head"><div><div class="section-title">{html.escape(title)}</div>'
        f'<div class="section-sub">{html.escape(subtitle)}</div></div></div>',
        unsafe_allow_html=True,
    )


def page_header(kicker, title, status_text="SMART CUSTOMER SUPPORT"):
    st.markdown(
        f"""
        <div class="topline">
          <div><div class="eyebrow">{html.escape(kicker)}</div>
          <div class="top-title">{html.escape(title)}</div></div>
          <div class="top-pill">✦ {html.escape(status_text)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------- SIDEBAR -----------------------------
with st.sidebar:
    st.markdown(
        """
        <div class="brand-wrap">
          <div class="brand-row">
            <div class="brand-mark">✨</div>
            <div><div class="brand-title">Sahulat AI</div>
              <div class="brand-sub">SMART SUPPORT PLATFORM</div></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown("<div class='eyebrow' style='padding:4px 0 9px'>WORKSPACE MENU</div>", unsafe_allow_html=True)
    page = st.radio(
        "Navigation",
        ["Overview", "AI Assistant", "Ticket Management", "About & Technology"],
        label_visibility="collapsed",
    )
    st.markdown(
        """
        <div class="sidebar-note">
          <div class="sidebar-note-title">✦ Your support companion</div>
          <div class="sidebar-note-copy">Bookings, service policies and customer support — brought together in one helpful assistant.</div>
        </div>
        <div class="sidebar-foot">POWERED BY FASTAPI · N8N · GROQ</div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------- OVERVIEW -----------------------------
if page == "Overview":
    page_header("YOUR CUSTOMER SUPPORT WORKSPACE", "A simpler way to get things done")
    st.markdown(
        """
        <div class="hero">
          <span class="hero-tag">✦ AGENTIC AI CUSTOMER SUPPORT</span>
          <div class="hero-title">Welcome to Sahulat AI</div>
          <p class="hero-copy">Your intelligent support companion. Get help with bookings, explore service information, understand policies and manage support tickets — all through one conversation.</p>
          <div class="hero-foot">💬 Ask naturally &nbsp; · &nbsp; ⚡ Get helpful answers &nbsp; · &nbsp; 🎫 Track support requests</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tickets = []
    api_connected = False
    try:
        tickets = get_tickets()
        api_connected = True
    except requests.RequestException:
        st.warning("FastAPI backend is not reachable. Start the sahulat-backend container to load live ticket data.")

    total_tickets = len(tickets)
    open_tickets = sum(1 for ticket in tickets if str(ticket.get("status", "")).lower() == "open")
    other_tickets = total_tickets - open_tickets

    section_heading("Support at a glance", "A quick overview of your current support activity")
    metric_cols = st.columns(3)
    metric_data = [
        ("🎫", "Total tickets", total_tickets, "All submitted support requests", "#edf0fb"),
        ("🟡", "Open tickets", open_tickets, "Awaiting further action", "#fff3df"),
        ("🌿", "Other statuses", other_tickets, "Tickets in other states", "#e8f5ee"),
    ]
    for col, (icon, label, value, hint, tint) in zip(metric_cols, metric_data):
        with col:
            st.markdown(
                f"""<div class="metric-card"><div class="metric-top"><div class="metric-icon" style="background:{tint}">{icon}</div></div>
                <div class="metric-label">{label}</div><div class="metric-value">{value:02d}</div><div class="metric-hint">{hint}</div></div>""",
                unsafe_allow_html=True,
            )

    section_heading("Everything you need", "Useful tools for everyday customer support")
    feature_data = [
        ("💬", "AI assistance", "Ask questions and get conversational support.", "#e8f5ee"),
        ("📅", "Booking help", "Retrieve booking and service information.", "#f0edfb"),
        ("📚", "FAQs & policies", "Find answers about service and refund policies.", "#fff1e8"),
        ("🎟️", "Ticket tracking", "Review submitted support requests and their status.", "#eaf1fb"),
    ]
    feature_cols = st.columns(4)
    for col, (icon, title, copy, tint) in zip(feature_cols, feature_data):
        with col:
            st.markdown(
                f"""<div class="feature-card"><div class="feature-icon" style="background:{tint}">{icon}</div>
                <div class="feature-title">{title}</div><div class="feature-copy">{copy}</div></div>""",
                unsafe_allow_html=True,
            )

    left, right = st.columns([1.35, 1], gap="large")
    with left:
        section_heading("Recent support tickets", "The latest requests recorded by the support system")
        if tickets:
            for ticket in tickets[:3]:
                render_ticket(ticket)
        else:
            st.markdown('<div class="panel"><div class="panel-title">No tickets to show yet</div><div class="panel-sub">Your submitted support tickets will appear here.</div></div>', unsafe_allow_html=True)
    with right:
        section_heading("System connection", "Live backend availability")
        if api_connected:
            st.markdown('<div class="status-banner">✓ FastAPI backend is responding successfully.</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="info-strip">Backend connection is currently unavailable. Ticket counts will update when the API is running.</div>', unsafe_allow_html=True)
        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        st.button(
            "↻ Refresh dashboard",
            use_container_width=True,
            key="refresh_dashboard_button",
            on_click=refresh_dashboard_data,
        )
        st.markdown('<div class="panel" style="margin-top:14px"><div class="panel-title">Need a hand?</div><div class="panel-sub">Open the AI Assistant to ask about a booking, policy or support issue.</div></div>', unsafe_allow_html=True)

# ----------------------------- AI ASSISTANT -----------------------------
elif page == "AI Assistant":
    page_header("CONVERSATIONAL SUPPORT", "Talk to Sahulat AI")
    st.markdown(
        """
        <div class="hero" style="padding:27px 30px">
          <span class="hero-tag">✦ YOUR AI SUPPORT ASSISTANT</span>
          <div class="hero-title" style="font-size:30px">How can we help today?</div>
          <p class="hero-copy">Ask about bookings, service policies or an existing issue. The assistant can look up information and create a support ticket after your confirmation.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<div class="status-banner">● Chat interface connected to your n8n agent workflow</div>', unsafe_allow_html=True)
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    components.iframe(N8N_CHAT_URL, height=680, scrolling=True)
    st.caption("If the chat does not load, check that the sahulat-n8n container is running and the workflow is active.")

# ----------------------------- TICKET MANAGEMENT -----------------------------
elif page == "Ticket Management":
    page_header("SUPPORT REQUESTS", "Ticket management")
    st.markdown('<div class="hero" style="padding:25px 30px"><span class="hero-tag">✦ YOUR SUPPORT HISTORY</span><div class="hero-title" style="font-size:29px">Every request, in one place.</div><p class="hero-copy">Search your submitted support tickets, filter by status and review the recorded details.</p></div>', unsafe_allow_html=True)
    try:
        tickets = get_tickets()
        if not tickets:
            st.info("No support tickets found yet.")
        else:
            search_col, status_col = st.columns([1.5, 1])
            with search_col:
                search_query = st.text_input("Search tickets", placeholder="Ticket ID or booking ID")
            statuses = sorted({str(ticket.get("status", "Unknown")) for ticket in tickets})
            with status_col:
                selected_status = st.selectbox("Filter by status", ["All statuses"] + statuses)
            filtered = tickets
            if selected_status != "All statuses":
                filtered = [t for t in filtered if str(t.get("status", "Unknown")) == selected_status]
            if search_query.strip():
                query = search_query.strip().lower()
                filtered = [t for t in filtered if query in str(t.get("ticket_id", t.get("id", ""))).lower() or query in str(t.get("booking_id", "")).lower()]
            st.caption(f"Showing {len(filtered)} of {len(tickets)} ticket(s)")
            if filtered:
                for ticket in filtered:
                    render_ticket(ticket)
                    ticket_id = safe_value(ticket, "ticket_id", "id")
                    with st.expander(f"View details · {ticket_id}"):
                        detail_cols = st.columns(2)
                        with detail_cols[0]:
                            st.write("**Customer ID**", safe_value(ticket, "customer_id"))
                            st.write("**Booking ID**", safe_value(ticket, "booking_id"))
                        with detail_cols[1]:
                            st.write("**Status**", safe_value(ticket, "status"))
                            st.write("**Created at**", safe_value(ticket, "created_at", "created"))
                        st.write("**Issue**")
                        st.write(safe_value(ticket, "issue", "description"))
            else:
                st.info("No tickets match the selected search and status filters.")
        st.button(
            "↻ Refresh tickets",
            use_container_width=True,
            key="refresh_tickets_button",
            on_click=refresh_dashboard_data,
        )
    except requests.RequestException:
        st.error("Unable to retrieve tickets. Please make sure the FastAPI backend is running on port 8002.")

# ----------------------------- ABOUT -----------------------------
elif page == "About & Technology":
    page_header("ABOUT THE PLATFORM", "Technology behind Sahulat AI")
    st.markdown(
        """
        <div class="hero">
          <span class="hero-tag">✦ SAHULAT SMART SUPPORT AI</span>
          <div class="hero-title">Support made smarter.</div>
          <p class="hero-copy">Sahulat AI combines conversational artificial intelligence with backend automation to help customers with booking-related questions, service policies and support tickets.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    section_heading("Technology stack", "The tools powering the application")
    techs = [
        ("🐍", "Python", "Core programming language", "#eaf1fb"),
        ("⚡", "FastAPI", "Backend REST API", "#e8f5ee"),
        ("🤖", "Groq LLM", "Language model for the agent", "#f0edfb"),
        ("🔗", "n8n", "Agent workflow automation", "#fff1e8"),
        ("🎨", "Streamlit", "Interactive application frontend", "#fceef1"),
        ("🗄️", "SQLite", "Support ticket database", "#eaf1fb"),
        ("🐳", "Docker", "Containerized services", "#e8f5ee"),
    ]
    tech_cols = st.columns(3)
    for index, (icon, title, copy, tint) in enumerate(techs):
        with tech_cols[index % 3]:
            st.markdown(
                f"""<div class="feature-card" style="margin-bottom:13px;min-height:145px"><div class="feature-icon" style="background:{tint}">{icon}</div>
                <div class="feature-title">{title}</div><div class="feature-copy">{copy}</div></div>""",
                unsafe_allow_html=True,
            )
    section_heading("Core capabilities", "What the current implementation supports")
    st.markdown(
        """
        <div class="panel">
          <div class="feature-title">✓ Conversational AI customer support</div>
          <div class="feature-title">✓ Booking information retrieval</div>
          <div class="feature-title">✓ FAQ and policy lookup</div>
          <div class="feature-title">✓ User-confirmed support ticket creation</div>
          <div class="feature-title">✓ Ticket listing and status review</div>
          <div class="feature-title">✓ Multilingual conversational support through the agent</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    section_heading("Developer resources", "Useful project links")
    st.markdown(f"[View GitHub repository]({GITHUB_URL})")
    st.code(f"FastAPI Swagger UI: {API_URL}/docs", language="text")
    try:
        health = get_api_health()
        st.success("FastAPI health endpoint responded successfully.")
        st.json(health)
    except requests.RequestException:
        st.warning("FastAPI health information is unavailable. Start the backend to view its status.")

# ----------------------------- FOOTER -----------------------------
st.markdown(
    """
    <div class="footer">
      ✦ SAHULAT SMART SUPPORT AI ✦<br>
      Intelligent · Helpful · Multilingual<br><br>
      Agentic AI Hackathon Project · 2026
    </div>
    """,
    unsafe_allow_html=True,
)
