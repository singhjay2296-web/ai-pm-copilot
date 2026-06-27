import streamlit as st
from groq import Groq
import os
import csv
import io
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(
    page_title="Jay Manral's AI Product Planning Workflow",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@700;800&display=swap');

/* ══════════════════════════════════════════
   FORCE LIGHT MODE ONLY — no dark/system
══════════════════════════════════════════ */
:root {
    --bg-main:       #F8F9FA;
    --bg-card:       #FFFFFF;
    --bg-sidebar:    #FFFFFF;
    --bg-input:      #FFFFFF;
    --bg-pill:       #FFFFFF;
    --bg-hover:      #F3F4F6;
    --bg-active:     #EEF0FD;
    --border:        #E5E7EB;
    --text-primary:  #111111;
    --text-secondary:#4B5563;
    --text-muted:    #9CA3AF;
    --accent:        #5B50E8;
    --accent-soft:   #EEF0FD;
    --accent-text:   #5B50E8;
    --success-bg:    #F0FDF4;
    --success-text:  #166534;
    --info-bg:       #EFF6FF;
    --info-text:     #1E40AF;
    --table-alt:     #F9FAFB;
}

/* ── FORCE LIGHT EVERYWHERE ── */
html, body,
[class*="css"],
[data-testid="stAppViewContainer"],
[data-testid="stHeader"],
[data-testid="stToolbar"],
.block-container,
.main,
[data-baseweb="tab-panel"] {
    background: var(--bg-main) !important;
    color: var(--text-primary) !important;
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* ── BRAND HEADER ── */
.brand-wrap {
    padding: 1.2rem 0 1rem 0;
    margin-bottom: 1.5rem;
    border-bottom: 2px solid var(--border);
    display: flex; align-items: center; gap: 1rem;
}
.brand-icon {
    background: linear-gradient(135deg, #5B50E8, #8B5CF6);
    border-radius: 12px; width: 48px; height: 48px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.4rem; flex-shrink: 0;
}
.brand-text-wrap { display: flex; flex-direction: column; }
.brand-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(1.0rem, 2.2vw, 1.5rem);
    font-weight: 800;
    color: var(--text-primary) !important;
    letter-spacing: -0.5px; line-height: 1.2;
    pointer-events: none; user-select: none;
}
.brand-title span { color: var(--accent); }
.brand-sub {
    font-size: 0.7rem; color: var(--text-muted) !important;
    font-weight: 500; letter-spacing: 1.5px;
    text-transform: uppercase; margin-top: 2px;
}

/* ── MODULE HEADER ── */
.mod-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.3rem; font-weight: 800;
    color: var(--text-primary) !important; margin-bottom: 2px;
}
.mod-sub {
    font-size: 0.82rem; color: var(--text-secondary) !important;
    margin-bottom: 1.2rem;
}

/* ── STEP GRID ── */
.step-grid {
    display: grid; grid-template-columns: repeat(4, 1fr);
    gap: 0.5rem; margin-bottom: 1.5rem;
}
.step-pill {
    background: var(--bg-pill); border: 1.5px solid var(--border);
    border-radius: 8px; padding: 0.6rem 0.8rem;
    font-size: 0.78rem; font-weight: 600;
    color: var(--accent-text) !important; text-align: center;
}

/* ── OPPORTUNITY TABLE ── */
.opp-table { width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.85rem; }
.opp-table th {
    background: var(--accent); color: #fff !important;
    padding: 0.6rem 1rem; text-align: left; font-weight: 600;
}
.opp-table td {
    padding: 0.55rem 1rem; border-bottom: 1px solid var(--border);
    color: var(--text-primary) !important; background: var(--bg-card);
}
.opp-table tr:nth-child(even) td { background: var(--table-alt); }

/* ── RESULT CARD ── */
.result-card {
    background: var(--bg-card); border: 1px solid var(--border);
    border-left: 4px solid var(--accent); border-radius: 10px;
    padding: 1.5rem; margin-top: 1rem; color: var(--text-primary) !important;
}

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background: var(--bg-sidebar) !important;
    border-right: 1.5px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text-primary) !important; }
.nav-divider {
    font-size: 0.63rem; font-weight: 700;
    letter-spacing: 1.5px; text-transform: uppercase;
    color: var(--text-muted) !important; padding: 0.8rem 0 0.3rem 0;
    border-top: 1px solid var(--border); margin-top: 0.5rem;
}

/* ── HIDE STREAMLIT THEME SWITCHER ── */
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
header[data-testid="stHeader"] { display: none !important; }
#MainMenu { visibility: hidden !important; }
footer { visibility: hidden !important; }

/* ── TOP PADDING FIX (since header hidden) ── */
.block-container { padding-top: 1.5rem !important; }
[data-testid="stSidebar"] .stButton > button {
    background: transparent !important;
    color: var(--text-secondary) !important;
    border: none !important;
    border-radius: 8px !important;
    text-align: left !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    padding: 0.5rem 0.8rem !important;
    width: 100% !important;
    justify-content: flex-start !important;
    box-shadow: none !important;
    transition: background 0.15s, color 0.15s !important;
    margin: 0.12rem 0 !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: var(--bg-hover) !important;
    color: var(--accent) !important;
    transform: none !important;
    opacity: 1 !important;
}

/* ── MAIN BUTTONS ── */
.stButton > button {
    background: linear-gradient(135deg, #5B50E8, #8B5CF6) !important;
    color: #ffffff !important; border: none !important;
    border-radius: 8px !important; font-weight: 700 !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    padding: 0.55rem 1.8rem !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    opacity: 0.9 !important; transform: translateY(-1px) !important;
}

/* ── INPUTS & LABELS ── */
label {
    color: var(--text-secondary) !important;
    font-size: 0.84rem !important; font-weight: 500 !important;
}
h1,h2,h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text-primary) !important;
}
p { color: var(--text-primary) !important; }
li { color: var(--text-primary) !important; }
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: var(--bg-input) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}
.stSelectbox > div > div {
    background: var(--bg-input) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
}
.stSelectbox svg { color: var(--text-secondary) !important; }

/* ── TABS ── */
.stTabs [data-baseweb="tab"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 600 !important;
    color: var(--text-secondary) !important;
}
.stTabs [aria-selected="true"] {
    color: var(--accent) !important;
    border-bottom-color: var(--accent) !important;
}
[data-baseweb="tab-panel"] {
    background: var(--bg-main) !important;
}

/* ── ALERTS ── */
.stSuccess {
    background: var(--success-bg) !important;
    color: var(--success-text) !important;
}
.stInfo {
    background: var(--info-bg) !important;
    color: var(--info-text) !important;
}

/* ── MARKDOWN ── */
[data-testid="stMarkdownContainer"] { color: var(--text-primary) !important; }
[data-testid="stMarkdownContainer"] p { color: var(--text-primary) !important; }
[data-testid="stMarkdownContainer"] li { color: var(--text-primary) !important; }
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: var(--text-primary) !important;
}
[data-testid="stMarkdownContainer"] strong { color: var(--text-primary) !important; }
[data-testid="stMarkdownContainer"] code {
    background: var(--bg-pill) !important;
    color: var(--accent) !important;
}

/* ── PROGRESS BAR ── */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #5B50E8, #8B5CF6) !important;
}

/* ── SPINNER ── */
.stSpinner { color: var(--accent) !important; }

/* ── SIDEBAR BRAND TEXT ── */
.sidebar-footer {
    margin-top: 2rem; padding-top: 1rem;
    border-top: 1px solid var(--border);
    font-size: 0.72rem; color: var(--text-muted) !important;
    line-height: 1.6;
}
.sidebar-footer b { color: var(--text-secondary) !important; }
</style>
""", unsafe_allow_html=True)

# ── BRAND HEADER ────────────────────────────────────────────────
st.markdown("""
<div class="brand-wrap">
  <div class="brand-icon">⚡</div>
  <div class="brand-text-wrap">
    <div class="brand-title">Jay Manral's <span>AI Product</span> Planning Workflow</div>
    <div class="brand-sub">Strategy × AI × Product Thinking</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── SESSION STATE (retains inputs across modules) ────────────────
defaults = {
    "product_idea": "", "sector": "Fintech", "target": "",
    "problem_stmt": "", "business_goal": "Acquisition",
    "full_results": {},
    "prd_product": "", "prd_user": "", "prd_sector": "Fintech",
    "prd_problem": "", "prd_metric": "", "prd_timeline": "3 Months",
    "prd_competitors": "", "prd_features": "",
    "story_feature": "", "story_user": "", "story_context": "",
    "comp_product": "", "comp_features": "", "comp_competitors": "", "comp_market": "",
    "metrics_type": "", "metrics_model": "Subscription (SaaS)",
    "metrics_stage": "Early (0-1K users)", "metrics_goal": "Acquire Users",
    "gng_feature": "", "gng_constraints": "",
    "review_product": "", "review_link": "",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── SIDEBAR ──────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="font-family:'Space Grotesk',sans-serif;font-size:1rem;
    font-weight:800;color:#1A1A2E;padding:0.5rem 0 0.8rem 0;
    border-bottom:2px solid #E8EAF6;margin-bottom:0.8rem;">
    ⚡ PM Suite
    </div>
    """, unsafe_allow_html=True)

    # Initialize active module
    if "active_module" not in st.session_state:
        st.session_state.active_module = "🚀 Full Planning Workflow"

    modules = [
        ("primary", "🚀 Full Planning Workflow"),
        ("divider", "🛠 Tools"),
        ("tool", "🧠 Product Intelligence Hub"),
        ("tool", "📄 PRD Generator"),
        ("tool", "📝 User Story Generator"),
        ("tool", "🔍 Competitor Analysis"),
        ("tool", "📊 Metrics Designer"),
        ("tool", "✅ Go/No-Go Framework"),
        ("tool", "💬 Review Analyzer"),
        ("tool", "🗺️ Wireframe Generator"),
        ("tool", "📅 Roadmap Generator"),
        ("tool", "🎫 Jira Export"),
    ]

    for mtype, mname in modules:
        if mtype == "divider":
            st.markdown(f'<div class="nav-divider">{mname}</div>',
                       unsafe_allow_html=True)
        else:
            is_active = st.session_state.active_module == mname
            if is_active:
                # Active state — styled via markdown, click does nothing (already here)
                st.markdown(f"""
                <div style="
                    background: #EEF0FD;
                    border-left: 3px solid #5B50E8;
                    border-radius: 8px;
                    padding: 0.5rem 0.8rem;
                    margin: 0.12rem 0;
                    font-size: 0.82rem;
                    font-weight: 700;
                    color: #5B50E8 !important;
                    cursor: default;
                    user-select: none;
                ">{mname}</div>
                """, unsafe_allow_html=True)
            else:
                # Inactive — real Streamlit button (clickable)
                if st.button(mname, key=f"nav_{mname}",
                            use_container_width=True):
                    st.session_state.active_module = mname
                    st.rerun()

    st.markdown("""
    <div class="sidebar-footer">
    <b>Jay Singh Manral</b><br>
    Strategy Consultant | IBM Consulting<br>
    MBA — IIT Bombay
    </div>""", unsafe_allow_html=True)

def ai(prompt, tokens=3000):
    r = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=tokens
    )
    return r.choices[0].message.content

def show(content, filename):
    st.markdown(f'<div class="result-card">{content}</div>', unsafe_allow_html=True)
    st.download_button("📥 Download", content, file_name=filename, mime="text/plain")



# ════════════════════════════════════════════════════════════════
# ROUTING
# ════════════════════════════════════════════════════════════════
mod = st.session_state.get("active_module", "🚀 Full Planning Workflow")

# ════════════════════════════════════════════════════════════════
# 🚀 FULL PLANNING WORKFLOW
# ════════════════════════════════════════════════════════════════
if mod == "🚀 Full Planning Workflow":
    st.markdown('<div class="mod-header">🚀 Full AI Product Planning Workflow</div>', unsafe_allow_html=True)
    st.markdown('<div class="mod-sub">One idea → Complete product strategy across 11 steps</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="step-grid">
        <div class="step-pill">1. Competitor Analysis</div>
        <div class="step-pill">2. Opportunities</div>
        <div class="step-pill">3. Feature Priority</div>
        <div class="step-pill">4. PRD</div>
        <div class="step-pill">5. User Stories</div>
        <div class="step-pill">6. Acceptance Criteria</div>
        <div class="step-pill">7. Metrics</div>
        <div class="step-pill">8. Go/No-Go</div>
        <div class="step-pill">9. Roadmap</div>
        <div class="step-pill">10. Wireframes</div>
        <div class="step-pill">11. Jira Export</div>
        <div class="step-pill">⭐ Opportunity Table</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.session_state.product_idea = st.text_area(
            "💡 Product Idea",
            value=st.session_state.product_idea,
            placeholder="e.g. AI-powered expense tracker for college students",
            height=80)
        st.session_state.problem_stmt = st.text_area(
            "🔍 Problem Statement",
            value=st.session_state.problem_stmt,
            placeholder="e.g. Students overspend because they have no real-time visibility into expenses",
            height=80)
    with col2:
        st.session_state.target = st.text_input(
            "👤 Target User",
            value=st.session_state.target,
            placeholder="e.g. College students aged 18-24")
        sectors = ["Fintech","Healthtech","Edtech","SaaS","E-commerce","Logistics","HR Tech","Other"]
        st.session_state.sector = st.selectbox(
            "🏢 Sector", sectors,
            index=sectors.index(st.session_state.sector) if st.session_state.sector in sectors else 0)
        goals = ["Acquisition","Retention","Revenue","Engagement","Cost Reduction"]
        st.session_state.business_goal = st.selectbox(
            "🎯 Business Goal", goals,
            index=goals.index(st.session_state.business_goal) if st.session_state.business_goal in goals else 0)

    if st.button("⚡ Run Full 11-Step Workflow", type="primary"):
        idea = st.session_state.product_idea
        prob = st.session_state.problem_stmt
        tgt = st.session_state.target
        sec = st.session_state.sector
        goal = st.session_state.business_goal

        if not idea:
            st.warning("Please enter your product idea.")
        else:
            prog = st.progress(0)
            status = st.empty()
            results = {}

            status.markdown("**Step 1/11 — Competitor Analysis...**")
            results["comp"] = ai(f"""Senior PM. Product: "{idea}" | Sector: {sec} | User: {tgt} | Problem: {prob}
Identify top 3-4 competitors. For each: positioning, top 3 strengths, top 3 weaknesses, pricing.
Feature matrix table: Feature | Our Product | Competitor A | B | C (use ✅❌🔶).
Include 8 key features. Keep concise.""", 1500)
            prog.progress(9)

            status.markdown("**Step 2/11 — Opportunity Detection...**")
            results["opp"] = ai(f"""Product: "{idea}" | Sector: {sec} | Goal: {goal} | Problem: {prob}
Competitors: {results['comp'][:400]}

List exactly 5 market opportunities. Use EXACTLY this format — no extra text:

OPP1_NAME: [short name, max 5 words]
OPP1_DESC: [one line description of the opportunity]
OPP1_SCORE: [score 60-95]

OPP2_NAME: [short name, max 5 words]
OPP2_DESC: [one line description]
OPP2_SCORE: [score 60-95]

OPP3_NAME: [short name, max 5 words]
OPP3_DESC: [one line description]
OPP3_SCORE: [score 60-95]

OPP4_NAME: [short name, max 5 words]
OPP4_DESC: [one line description]
OPP4_SCORE: [score 60-95]

OPP5_NAME: [short name, max 5 words]
OPP5_DESC: [one line description]
OPP5_SCORE: [score 60-95]

INSIGHT: Competitors focus on [X] but ignore [Y] — creating gap for [Z]""", 800)
            prog.progress(18)

            status.markdown("**Step 3/11 — Feature Prioritization...**")
            results["feat"] = ai(f"""Product: "{idea}" | Goal: {goal}
Opportunities: {results['opp'][:400]}
MoSCoW prioritization:
MUST HAVE (4-5): Feature | Reason | RICE Score 1-10
SHOULD HAVE (3-4): Feature | Reason
COULD HAVE (2-3): Feature | Reason
WON'T HAVE (2): Feature | Reason""", 900)
            prog.progress(27)

            status.markdown("**Step 4/11 — PRD Generation...**")
            results["prd"] = ai(f"""Senior PM writing PRD.
Product: "{idea}" | Sector: {sec} | User: {tgt} | Problem: {prob} | Goal: {goal}
Features: {results['feat'][:400]}
Sections:
1. Product Vision & Value Prop
2. Problem Statement (3 points)
3. User Persona (primary)
4. Feature Requirements (MoSCoW from above)
5. Success Metrics (North Star + 3 KPIs)
6. Assumption Tracker: Known Facts | Assumptions | Validation Needed
7. Risk Assessment: Technical | Adoption | Compliance | Business risk""", 2000)
            prog.progress(36)

            status.markdown("**Step 5/11 — User Stories...**")
            results["stories"] = ai(f"""Write 3 core user stories for: "{idea}" | User: {tgt}
For each:
STORY: As a [user], I want [action] so that [benefit]
PRIORITY: Must/Should/Could | STORY POINTS: 1/2/3/5/8""", 700)
            prog.progress(45)

            status.markdown("**Step 6/11 — Acceptance Criteria...**")
            results["ac"] = ai(f"""For these stories: {results['stories'][:400]}
For each story:
ACCEPTANCE CRITERIA:
✅ Given [context], when [action], then [outcome] (3 criteria per story)
EDGE CASES:
⚠️ Edge case 1, 2, 3""", 900)
            prog.progress(54)

            status.markdown("**Step 7/11 — Metrics Framework...**")
            results["metrics"] = ai(f"""Design metrics for: "{idea}" | Sector: {sec} | Goal: {goal}
1. North Star Metric (the ONE metric + why)
2. Input Metrics Tree: NSM → Activation → Retention → Revenue
3. AARRR: metric + target + improvement tactic for each
4. OKR: 1 objective, 3 key results with numbers
5. Red/Yellow metric alerts with thresholds
6. Industry benchmarks (DAU/MAU, churn, LTV:CAC, NPS)""", 1200)
            prog.progress(63)

            status.markdown("**Step 8/11 — Go/No-Go Decision...**")
            results["gng"] = ai(f"""CPO decision for: "{idea}" | Sector: {sec} | Goal: {goal}
Problem: {prob}
RICE Score: Reach/Impact/Confidence/Effort (1-10 each) + Total + Interpretation
Opportunity Score: Market × Urgency × Feasibility / 10
Effort vs Impact Quadrant
VERDICT: GO ✅ / PILOT FIRST 🔶 / NO-GO ❌ + top 3 reasons
If GO: 30-day action plan
If PILOT: what to test + success threshold""", 1000)
            prog.progress(72)

            status.markdown("**Step 9/11 — Roadmap...**")
            results["roadmap"] = ai(f"""Product roadmap for: "{idea}" | Goal: {goal}
Features: {results['feat'][:400]}
Generate quarterly roadmap:
Q1 (Foundation): 3-4 items with owner + outcome
Q2 (Growth): 3-4 items
Q3 (Scale): 3-4 items
Q4 (Optimize): 2-3 items
Format cleanly. Each item: Feature | Owner | Success Metric""", 900)
            prog.progress(81)

            status.markdown("**Step 10/11 — Generating Visual Wireframes...**")
            results["wire"] = ai(f"""You are an expert UI/UX designer and HTML/CSS developer.
Create a complete, beautiful, realistic HTML wireframe for a Mobile App called "{idea}".
Screens needed: Onboarding, Home Dashboard, Core Feature Screen

CRITICAL RULES:
1. Output ONLY raw HTML — no explanation, no markdown, no backticks
2. Start with <!DOCTYPE html> and end with </html>
3. All CSS must be inline in <style> tag in <head>
4. Generate exactly 3 phone mockups displayed VERTICALLY (one below another, centered)
5. Each screen must look like a REAL mobile app screen inside a phone shell
6. Phone shell: dark rounded rectangle like iPhone, width 280px
7. Use realistic UI elements: navbars, cards, buttons, icons (use emojis as icons)
8. Primary color: #4F46E5
9. Make it visually impressive — real gradients, shadows, proper spacing
10. Each screen must have: status bar, actual content, bottom nav
11. Screens layout: flex column, centered, gap:2rem between phones
12. Add "{idea}" as heading at top of page
13. Add screen label below each phone
14. Font: Segoe UI or system-ui
15. Make screens specific to "{idea}" — use realistic dummy data""", 4000)
            prog.progress(90)

            status.markdown("**Step 11/11 — Jira Tickets...**")
            results["jira"] = ai(f"""Generate Jira-ready tickets for: "{idea}"
Features: {results['feat'][:400]}
Format:
EPIC 1: [Name]
  STORY 1.1: [Title] | Points: X | Priority: High/Med/Low
    TASK: [Specific dev task]
    TASK: [Specific dev task]
  STORY 1.2: [Title] | Points: X
EPIC 2: [Name]
  ...
Generate 2 epics with 2-3 stories each and 2 tasks per story.""", 1000)
            prog.progress(100)
            status.empty()

            st.session_state.full_results = results
            st.success("✅ Full 11-Step Workflow Complete!")

    # Show results if available
    if st.session_state.full_results:
        results = st.session_state.full_results

        tabs = st.tabs([
            "🔍 Competitors", "💡 Opportunities", "📋 Features",
            "📄 PRD", "📝 Stories", "✅ Criteria",
            "📊 Metrics", "🚦 Go/No-Go", "📅 Roadmap",
            "🗺️ Wireframes", "🎫 Jira"
        ])

        with tabs[0]: st.markdown(results.get("comp",""))
        with tabs[1]:
            opp_text = results.get("opp","")

            # Parse structured opportunity data
            opps = []
            lines = opp_text.split("\n")
            current = {}
            for line in lines:
                line = line.strip()
                for n in range(1,6):
                    if line.startswith(f"OPP{n}_NAME:"):
                        current[f"name{n}"] = line.split(":",1)[1].strip()
                    elif line.startswith(f"OPP{n}_DESC:"):
                        current[f"desc{n}"] = line.split(":",1)[1].strip()
                    elif line.startswith(f"OPP{n}_SCORE:"):
                        try:
                            current[f"score{n}"] = int(''.join(filter(str.isdigit, line.split(":",1)[1].strip()))[:2])
                        except:
                            current[f"score{n}"] = 75

            for n in range(1,6):
                name = current.get(f"name{n}","")
                desc = current.get(f"desc{n}","")
                score = current.get(f"score{n}", 70 + n*3)
                if name:
                    opps.append((n, name, desc, score))

            # Extract insight line
            insight = ""
            for line in lines:
                if line.strip().startswith("INSIGHT:"):
                    insight = line.split(":",1)[1].strip()

            if insight:
                st.info(f"💡 **Key Insight:** {insight}")

            st.markdown("#### 📊 Opportunity Score Table")
            if opps:
                rows_html = ""
                for sno, name, desc, score in opps:
                    color = "#10B981" if score >= 85 else "#5B50E8" if score >= 75 else "#F59E0B"
                    rows_html += f"""<tr>
                        <td style='text-align:center;font-weight:700;color:#5B50E8'>{sno}</td>
                        <td><b>{name}</b><br><span style='font-size:0.78rem;color:#6B7280'>{desc}</span></td>
                        <td style='text-align:center'><b style='color:{color};font-size:1rem'>{score}/100</b></td>
                    </tr>"""
                st.markdown(f"""
                <table class="opp-table">
                <tr><th style='width:60px'>S.No</th><th>Opportunity</th><th style='width:110px'>Score (/100)</th></tr>
                {rows_html}
                </table>""", unsafe_allow_html=True)
            else:
                # Fallback — show raw text
                st.markdown(opp_text)

        with tabs[2]: st.markdown(results.get("feat",""))
        with tabs[3]: st.markdown(results.get("prd",""))
        with tabs[4]: st.markdown(results.get("stories",""))
        with tabs[5]: st.markdown(results.get("ac",""))
        with tabs[6]: st.markdown(results.get("metrics",""))
        with tabs[7]: st.markdown(results.get("gng",""))
        with tabs[8]: st.markdown(results.get("roadmap",""))
        with tabs[9]:
            wire_html = results.get("wire","")
            if wire_html and "<!DOCTYPE" in wire_html:
                st.components.v1.html(wire_html, height=900, scrolling=True)
                st.download_button("📥 Download Wireframe HTML", wire_html,
                                  file_name="Wireframes.html", mime="text/html")
            else:
                st.markdown(wire_html)
        with tabs[10]:
            st.markdown(results.get("jira",""))
            jira_text = results.get("jira","")
            rows = [["Type","Title","Story Points","Priority"]]
            for line in jira_text.split("\n"):
                if line.strip().startswith("EPIC"):
                    rows.append(["Epic", line.replace("EPIC","").strip()[:60], "", "High"])
                elif line.strip().startswith("STORY"):
                    parts = line.split("|")
                    title = parts[0].replace("STORY","").strip()[:60]
                    pts = next((p.strip().replace("Points:","").strip() for p in parts if "Points" in p), "3")
                    pri = next((p.strip().replace("Priority:","").strip() for p in parts if "Priority" in p), "Medium")
                    rows.append(["Story", title, pts, pri])
                elif line.strip().startswith("TASK"):
                    rows.append(["Task", line.replace("TASK:","").strip()[:60], "1", "Medium"])
            if len(rows) > 1:
                buf = io.StringIO()
                csv.writer(buf).writerows(rows)
                st.download_button("📥 Export Jira CSV", buf.getvalue(),
                                  file_name="jira_tickets.csv", mime="text/csv")

        all_text = "\n\n".join([f"=== {k.upper()} ===\n{v}" for k,v in results.items()])
        st.download_button("📥 Download Full Report", all_text,
                          file_name="Full_PM_Workflow.txt", mime="text/plain")

# ════════════════════════════════════════════════════════════════
# 🧠 PRODUCT INTELLIGENCE HUB
# ════════════════════════════════════════════════════════════════
elif mod == "🧠 Product Intelligence Hub":
    st.markdown('<div class="mod-header">🧠 Product Intelligence Hub ⭐</div>', unsafe_allow_html=True)
    st.markdown('<div class="mod-sub">Product name + competitors + optional reviews → Full competitive intelligence</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        hub_product = st.text_input("Product Name", placeholder="e.g. Zepto, Notion, Swiggy")
        hub_comp_urls = st.text_area("Competitor Names", placeholder="e.g. Blinkit, Instamart, BigBasket", height=80)
    with col2:
        hub_sector = st.selectbox("Sector", ["Fintech","Healthtech","Edtech","SaaS","E-commerce","Logistics","HR Tech","Other"])
        hub_target = st.text_input("Target User", placeholder="e.g. Urban millennials in India")

    hub_reviews = st.text_area(
        "📋 Paste User Reviews (optional — from Play Store, App Store, Twitter etc.)",
        placeholder="⭐⭐ App crashes on checkout\n⭐⭐⭐⭐ Love the UI but needs dark mode\n⭐ Support takes 3 days to respond",
        height=130)
    st.caption("💡 Tip: Copy reviews manually from Play Store / App Store / G2 / Trustpilot and paste here for richer analysis.")

    if st.button("🧠 Run Intelligence Analysis", type="primary"):
        if not hub_product:
            st.warning("Please enter a product name.")
        else:
            with st.spinner("Running intelligence scan..."):
                reviews_context = f"\nUSER REVIEWS PROVIDED:\n{hub_reviews}" if hub_reviews.strip() else "\n(No reviews provided — use market knowledge)"

                intel = ai(f"""Senior Product Intelligence Analyst at McKinsey.
Product: {hub_product} | Sector: {hub_sector} | Target User: {hub_target}
Competitors: {hub_comp_urls}
{reviews_context}

Provide complete intelligence report:

1. PRODUCT OVERVIEW
   - What it does, target user, business model, estimated market share

2. COMPETITOR ANALYSIS
   Feature matrix table: Feature | {hub_product} | Comp A | Comp B | Comp C
   Use ✅ Yes | ❌ No | 🔶 Partial
   Include 8-10 key features

3. REVIEW INSIGHTS {"(based on provided reviews + market knowledge)" if hub_reviews.strip() else "(based on market knowledge)"}
   Top Complaints (3-4 with frequency estimate %):
   🔴 [Complaint] — ~X% users
   Feature Requests (3-4 ranked by demand):
   ⭐ [Feature] — X users asking
   Sentiment: Positive X% | Negative X% | Neutral X%

4. PAIN POINTS
   🔴 Critical: [pain] — affects ~X% users
   🟡 Moderate: [pain] — affects ~X% users
   🟢 Minor: [pain] — affects ~X% users

5. OPPORTUNITY AREAS (5 total)
   S.No | Opportunity | Score /100 | Why competitors miss this

6. SUGGESTED FEATURES
   Feature | Priority | Estimated Impact | Effort

7. STRATEGIC RECOMMENDATION
   Top 3 actions to win in this market in next 90 days

Write like McKinsey product strategy team. Be specific with numbers.""", 3000)

            st.success("✅ Intelligence Report Ready!")
            st.markdown(intel)
            st.download_button("📥 Download Intel Report", intel,
                              file_name=f"Intel_{hub_product}.txt", mime="text/plain")

# ════════════════════════════════════════════════════════════════
# TOOLS
# ════════════════════════════════════════════════════════════════
elif mod == "📄 PRD Generator":
        st.markdown('<div class="mod-header">📄 PRD Generator</div>', unsafe_allow_html=True)
        st.markdown('<div class="mod-sub">Complete PRD with Gap Detection, Assumption Tracker & Risk Matrix</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.session_state.prd_product = st.text_input("Product Name", value=st.session_state.prd_product, placeholder="e.g. AI Expense Tracker")
            st.session_state.prd_user = st.text_input("Target User", value=st.session_state.prd_user, placeholder="e.g. Finance teams in SMEs")
            st.session_state.prd_sector = st.selectbox("Sector", ["Fintech","Healthtech","Edtech","SaaS","E-commerce","Logistics","HR Tech","Other"])
        with col2:
            st.session_state.prd_problem = st.text_area("Problem Statement", value=st.session_state.prd_problem, placeholder="What problem does this solve?", height=90)
            st.session_state.prd_metric = st.text_area("Success Metrics", value=st.session_state.prd_metric, placeholder="How will you measure success?", height=90)

        col3, col4 = st.columns(2)
        with col3:
            st.session_state.prd_timeline = st.selectbox("Timeline", ["1 Month","3 Months","6 Months","1 Year"])
            st.session_state.prd_competitors = st.text_input("Competitors", value=st.session_state.prd_competitors, placeholder="e.g. Expensify, Zoho")
        with col4:
            st.session_state.prd_features = st.text_area("Key Features", value=st.session_state.prd_features, placeholder="What will your product do?", height=80)

        if st.button("📄 Generate PRD", type="primary"):
            with st.spinner("Generating PRD..."):
                result = ai(f"""Senior PM at Google writing complete PRD.
Product: {st.session_state.prd_product} | Sector: {st.session_state.prd_sector}
User: {st.session_state.prd_user} | Problem: {st.session_state.prd_problem}
Metrics: {st.session_state.prd_metric} | Timeline: {st.session_state.prd_timeline}
Competitors: {st.session_state.prd_competitors} | Features: {st.session_state.prd_features}

1. EXECUTIVE SUMMARY (vision, value prop, market size)
2. PROBLEM STATEMENT (3-4 pain points with user impact)
3. USER PERSONAS (primary + secondary)
4. FEATURE GAP DETECTION: Missing features vs competitors | Differentiators | Must-have vs Nice-to-have
5. PRODUCT REQUIREMENTS (MoSCoW — 4 categories)
6. USER JOURNEY (signup to value moment)
7. SUCCESS METRICS: North Star + 4 primary KPIs + 3 secondary
8. ASSUMPTION TRACKER: Known Facts | Assumptions | Validation Method
9. RISK MATRIX: Technical | Adoption | Compliance | Business (each: risk + probability + mitigation)
10. TECHNICAL REQUIREMENTS (platform, integrations, security)
11. LAUNCH CHECKLIST (pre/launch/post — 5 each)
12. TIMELINE & MILESTONES for {st.session_state.prd_timeline}""", 3000)
            st.success("✅ PRD Generated!")
            st.markdown(result)
            st.download_button("📥 Download PRD", result, file_name=f"PRD_{st.session_state.prd_product}.txt", mime="text/plain")

# ── USER STORY GENERATOR ───────────────────────────────────
elif mod == "📝 User Story Generator":
        st.markdown('<div class="mod-header">📝 User Story Generator</div>', unsafe_allow_html=True)
        st.markdown('<div class="mod-sub">Stories with Acceptance Criteria, Edge Cases & Sprint Planning</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.session_state.story_feature = st.text_input("Feature Name", value=st.session_state.story_feature, placeholder="e.g. OTP Login")
            st.session_state.story_user = st.text_input("User Type", value=st.session_state.story_user, placeholder="e.g. New User, Admin")
        with col2:
            st.session_state.story_context = st.text_input("Product Context", value=st.session_state.story_context, placeholder="e.g. B2B SaaS expense tool")
            num = st.selectbox("Number of Stories", ["3","5","8","10"])
            priority = st.selectbox("Priority", ["High — Must Have","Medium — Should Have","Low — Could Have"])

        if st.button("📝 Generate Stories", type="primary"):
            with st.spinner("Generating..."):
                result = ai(f"""Senior PM writing {num} user stories.
Feature: {st.session_state.story_feature} | User: {st.session_state.story_user} | Product: {st.session_state.story_context}
For EACH story:
USER STORY [N]: [Title]
STORY: As a {st.session_state.story_user}, I want [action] so that [benefit]
PRIORITY: {priority} | STORY POINTS: [1/2/3/5/8/13]
ACCEPTANCE CRITERIA:
✅ Given [context], when [action], then [outcome] (3 per story)
EDGE CASES:
⚠️ [Edge case 1 e.g. network failure]
⚠️ [Edge case 2 e.g. invalid input]
⚠️ [Edge case 3 e.g. session timeout]
DEFINITION OF DONE: 3 checkboxes
After all stories: SPRINT RECOMMENDATION (order, total points, sprint duration)""", 2500)
            st.success("✅ Stories Generated!")
            st.markdown(result)
            st.download_button("📥 Download", result, file_name=f"Stories_{st.session_state.story_feature}.txt", mime="text/plain")

# ── COMPETITOR ANALYSIS ────────────────────────────────────
elif mod == "🔍 Competitor Analysis":
        st.markdown('<div class="mod-header">🔍 Competitor Analysis</div>', unsafe_allow_html=True)
        st.markdown('<div class="mod-sub">Feature Matrix, Opportunity Finder, SWOT & Positioning</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.session_state.comp_product = st.text_input("Your Product", value=st.session_state.comp_product, placeholder="e.g. AI Expense Tracker")
            st.session_state.comp_features = st.text_area("Your Key Features", value=st.session_state.comp_features, height=90, placeholder="What does your product do?")
        with col2:
            st.session_state.comp_competitors = st.text_area("Competitors", value=st.session_state.comp_competitors, height=90, placeholder="e.g. Expensify, Zoho, SAP Concur")
            st.session_state.comp_market = st.text_input("Target Market", value=st.session_state.comp_market, placeholder="e.g. Indian SMEs")

        if st.button("🔍 Analyze", type="primary"):
            with st.spinner("Analyzing..."):
                result = ai(f"""Senior Product Strategist.
Our Product: {st.session_state.comp_product} | Features: {st.session_state.comp_features}
Competitors: {st.session_state.comp_competitors} | Market: {st.session_state.comp_market}

1. MARKET OVERVIEW (size, growth, trends)
2. COMPETITOR PROFILES: positioning, top 3 strengths, top 3 weaknesses, pricing
3. FEATURE MATRIX (table): Feature | Our Product | Comp A | B | C (✅❌🔶) — 8-10 features
4. OPPORTUNITY FINDER: "Competitors focus on X but ignore Y" — 3 specific opportunities with market potential
5. SWOT ANALYSIS (3 per quadrant)
6. POSITIONING STATEMENT: "Unlike [competitor], [our product] is the only [category] that [differentiator] for [user] who [need]" — 2 options
7. WINNING STRATEGY: where to compete, where to avoid, blue ocean, quick wins (90 days)""", 2500)
            st.success("✅ Analysis Complete!")
            st.markdown(result)
            st.download_button("📥 Download", result, file_name=f"Comp_{st.session_state.comp_product}.txt", mime="text/plain")

# ── METRICS DESIGNER ───────────────────────────────────────
elif mod == "📊 Metrics Designer":
        st.markdown('<div class="mod-header">📊 Product Metrics Designer</div>', unsafe_allow_html=True)
        st.markdown('<div class="mod-sub">North Star, Metrics Tree, OKRs & Alert Thresholds</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.session_state.metrics_type = st.text_input("Product Type", value=st.session_state.metrics_type, placeholder="e.g. B2B SaaS, Mobile App")
            st.session_state.metrics_model = st.selectbox("Business Model", ["Subscription (SaaS)","Marketplace","Freemium","Transaction-based","Advertising","Enterprise"])
        with col2:
            st.session_state.metrics_stage = st.selectbox("Stage", ["Pre-launch","Early (0-1K users)","Growth (1K-100K)","Scale (100K+)"])
            st.session_state.metrics_goal = st.selectbox("Primary Goal", ["Acquisition","Retention","Revenue","Engagement","Cost Reduction"])

        if st.button("📊 Design Framework", type="primary"):
            with st.spinner("Designing..."):
                result = ai(f"""Head of Product Analytics.
Product: {st.session_state.metrics_type} | Model: {st.session_state.metrics_model}
Stage: {st.session_state.metrics_stage} | Goal: {st.session_state.metrics_goal}

1. NORTH STAR METRIC: the ONE metric + why + how to measure + industry examples (e.g. Ecommerce→Orders/User, UPI→Transactions/User)
2. INPUT METRICS TREE (hierarchy):
   NORTH STAR
   ├── Acquisition → metric + target
   ├── Activation → metric + target
   │   └── sub-metric
   ├── Retention → metric + target
   └── Revenue → metric + target
3. AARRR: metric + target + tactic for each stage
4. OKR (2 objectives, 3 KRs each with numbers)
5. METRIC ALERTS:
   🔴 RED (action needed): metric | threshold | action
   🟡 YELLOW (monitor): metric | threshold | action
   🟢 GREEN (healthy): metric | threshold
6. INDUSTRY BENCHMARKS: DAU/MAU, churn, LTV:CAC, NPS, activation rate (with numbers)""", 2000)
            st.success("✅ Metrics Framework Ready!")
            st.markdown(result)
            st.download_button("📥 Download", result, file_name=f"Metrics_{st.session_state.metrics_type}.txt", mime="text/plain")

# ── GO/NO-GO ───────────────────────────────────────────────
elif mod == "✅ Go/No-Go Framework":
        st.markdown('<div class="mod-header">✅ Go/No-Go Framework</div>', unsafe_allow_html=True)
        st.markdown('<div class="mod-sub">RICE Scoring, Opportunity Score & Investment Recommendation</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.session_state.gng_feature = st.text_input("Feature / Product", value=st.session_state.gng_feature, placeholder="e.g. AI chatbot for support")
            user_impact = st.selectbox("User Impact", ["High — Critical pain","Medium — Nice to have","Low — Minor improvement"])
            effort = st.selectbox("Engineering Effort", ["Low — 1-2 weeks","Medium — 1-2 months","High — 3-6 months","Very High — 6+ months"])
        with col2:
            revenue = st.selectbox("Revenue Impact", ["High — Direct driver","Medium — Indirect","Low — No direct revenue"])
            strategic = st.selectbox("Strategic Fit", ["Strong — Core roadmap","Moderate — Complements","Weak — Nice to have"])
            st.session_state.gng_constraints = st.text_area("Constraints", value=st.session_state.gng_constraints, placeholder="Budget, timeline, team...", height=80)

        if st.button("✅ Run Analysis", type="primary"):
            with st.spinner("Analyzing..."):
                result = ai(f"""CPO making investment decision.
Feature: {st.session_state.gng_feature} | User Impact: {user_impact}
Effort: {effort} | Revenue: {revenue} | Strategic: {strategic}
Constraints: {st.session_state.gng_constraints}

1. RICE SCORING: Reach (score+reason) | Impact (score+reason) | Confidence (score+reason) | Effort (score+reason)
   RICE = (R×I×C)/E = [total] — interpretation
2. OPPORTUNITY SCORING: Market Size | Urgency | Feasibility | Competitive Advantage (each /10) → Total /10
3. EFFORT vs IMPACT: quadrant + recommendation
4. ━━━ VERDICT: GO ✅ / PILOT FIRST 🔶 / NO-GO ❌ ━━━ + confidence + top 3 reasons
5. IF GO: team size, MVP scope, timeline, 30-day plan
6. IF PILOT: what to test, success threshold, timeline
7. IF NO-GO: dealbreakers, alternatives
8. STAKEHOLDER PITCH: 3-sentence version for leadership""", 1500)
            st.success("✅ Decision Ready!")
            st.markdown(result)
            st.download_button("📥 Download", result, file_name=f"GoNoGo_{st.session_state.gng_feature}.txt", mime="text/plain")

# ── REVIEW ANALYZER ────────────────────────────────────────
elif mod == "💬 Review Analyzer":
        st.markdown('<div class="mod-header">💬 Product Review Analyzer</div>', unsafe_allow_html=True)
        st.markdown('<div class="mod-sub">Paste reviews from any platform → AI gives instant analysis, pain points & PRD updates</div>', unsafe_allow_html=True)

        st.info("💡 **How to get reviews:** Go to Play Store / App Store / G2 / Trustpilot → Copy reviews → Paste below. Works with any platform!")

        col1, col2 = st.columns(2)
        with col1:
            st.session_state.review_product = st.text_input("Product Name",
                value=st.session_state.review_product,
                placeholder="e.g. Zepto, Notion, Swiggy")
            review_source = st.selectbox("Review Source", [
                "Google Play Store",
                "Apple App Store",
                "G2 / Capterra",
                "Trustpilot",
                "Twitter / Social Media",
                "Customer Support Tickets",
                "Survey Responses",
                "Mixed Sources"
            ])
        with col2:
            focus = st.selectbox("Analysis Focus", [
                "Overall Product",
                "Onboarding Experience",
                "Performance & Speed",
                "UI/UX Design",
                "Core Feature",
                "Customer Support",
                "Pricing"
            ])
            num_reviews = st.selectbox("Approx. Reviews Count",
                ["5-10","10-25","25-50","50-100","100+"])

        paste_reviews = st.text_area(
            "📋 Paste Reviews Here",
            placeholder="""Paste reviews directly from Play Store / App Store / G2 etc. Example:

⭐⭐ - App crashes every time I try to checkout
⭐⭐⭐⭐⭐ - Love the UI but wish it had dark mode
⭐ - Customer support took 3 days to respond
⭐⭐⭐ - Good concept but too many bugs on Android
⭐⭐⭐⭐ - Fast delivery but tracking feature needs work
⭐⭐ - Login keeps failing after OTP""",
            height=220)

        if st.button("💬 Analyze Reviews", type="primary"):
            product = st.session_state.review_product
            if not product:
                st.warning("Please enter product name.")
            elif not paste_reviews.strip():
                st.warning("Please paste some reviews to analyze.")
            else:
                with st.spinner("Analyzing reviews..."):
                    result = ai(f"""Senior PM doing voice-of-customer analysis.
Product: {product} | Source: {review_source} | Focus: {focus}
Approx reviews: {num_reviews}

REVIEWS TO ANALYZE:
{paste_reviews}

Provide complete analysis:

1. SENTIMENT OVERVIEW
   Overall: Positive X% | Neutral X% | Negative X%
   Avg Rating: X/5 | Key Emotion: [Frustrated/Satisfied/Confused/Delighted]

2. TOP COMPLAINTS (ranked by frequency)
   🔴 [Issue] — ~X% reviews | Severity: Critical/High/Medium
   🔴 [Issue] — ~X% reviews | Severity: Critical/High/Medium
   🟡 [Issue] — ~X% reviews | Severity: Medium/Low

3. FEATURE REQUESTS (ranked by demand)
   ⭐ [Feature] — X users asking | Priority: High/Med/Low
   ⭐ [Feature] — X users asking | Priority: High/Med/Low
   ⭐ [Feature] — X users asking | Priority: High/Med/Low

4. WHAT USERS LOVE (never break these)
   ✅ [Loved aspect 1]
   ✅ [Loved aspect 2]
   ✅ [Loved aspect 3]

5. SENTIMENT BY CATEGORY
   Performance: [Positive/Negative/Neutral] — reason
   UI/UX: [Positive/Negative/Neutral] — reason
   Features: [Positive/Negative/Neutral] — reason
   Support: [Positive/Negative/Neutral] — reason
   Pricing: [Positive/Negative/Neutral] — reason

6. PRD UPDATES RECOMMENDED
   ADD TO MUST HAVE:
   - [Feature/fix + urgency reason]
   ADD TO SHOULD HAVE:
   - [Feature]
   DEPRIORITIZE:
   - [Feature users don't care about]

7. IMMEDIATE ACTIONS (next 2 weeks)
   🚨 [Critical fix 1 + why urgent]
   🚨 [Critical fix 2 + why urgent]

8. EXEC SUMMARY
   3 sentences for product leadership presentation.

Quote actual reviews where relevant. Be specific.""", 2000)

                st.success("✅ Analysis Complete!")
                st.markdown(result)
                st.download_button("📥 Download Analysis", result,
                                  file_name=f"Reviews_{product}.txt",
                                  mime="text/plain")

# ── WIREFRAME GENERATOR ────────────────────────────────────
elif mod == "🗺️ Wireframe Generator":
    st.markdown('<div class="mod-header">🗺️ Wireframe Generator</div>', unsafe_allow_html=True)
    st.markdown('<div class="mod-sub">Generate actual visual phone screens — download & open in browser</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        wire_product = st.text_input("Product Name", placeholder="e.g. AI Expense Tracker")
        wire_desc = st.text_area("What does it do?",
            placeholder="e.g. Helps college students track daily expenses with AI categorization",
            height=80)
        wire_type = st.selectbox("App Type", ["Mobile App","Web App"])
    with col2:
        wire_screens = st.multiselect("Screens to Generate", [
            "Onboarding","Home Dashboard",
            "Core Feature","Profile/Settings",
            "Checkout/Payment","Search",
            "Login/Signup","Notifications"
        ], default=["Onboarding","Home Dashboard","Core Feature"])
        wire_color = st.color_picker("Primary Brand Color", "#4F46E5")
        wire_style = st.selectbox("Design Style", [
            "Clean/Minimal","Bold/Colorful",
            "Professional/Corporate","Friendly/Consumer"])

    if st.button("🗺️ Generate Visual Wireframes", type="primary"):
        if not wire_product:
            st.warning("Please enter a product name.")
        else:
            with st.spinner("AI is designing your screens... 30-60 seconds ⏳"):
                screens_str = ', '.join(wire_screens)
                accent = wire_color

                # AI generates screen content only
                screen_content = ai(f"""Product: "{wire_product}" | Style: {wire_style}
Screens: {screens_str}
Description: {wire_desc}

For EACH screen, output EXACTLY in this format:

SCREEN: [screen name]
HEADER: [header title text]
LINE1: [first content line - realistic data]
LINE2: [second content line - realistic data]
LINE3: [third content line - realistic data]
BUTTON: [primary button text]
NAV: [tab1] | [tab2] | [tab3] | [tab4]

Repeat for each screen. Use realistic data specific to {wire_product}.""", 1500)

                # Parse AI content
                screens_data = []
                current = {}
                for line in screen_content.split("\n"):
                    line = line.strip()
                    if line.startswith("SCREEN:"):
                        if current.get("name"): screens_data.append(current)
                        current = {"name": line.split(":",1)[1].strip()}
                    elif line.startswith("HEADER:"): current["header"] = line.split(":",1)[1].strip()
                    elif line.startswith("LINE1:"): current["line1"] = line.split(":",1)[1].strip()
                    elif line.startswith("LINE2:"): current["line2"] = line.split(":",1)[1].strip()
                    elif line.startswith("LINE3:"): current["line3"] = line.split(":",1)[1].strip()
                    elif line.startswith("BUTTON:"): current["button"] = line.split(":",1)[1].strip()
                    elif line.startswith("NAV:"):
                        navs = line.split(":",1)[1].strip().split("|")
                        current["nav"] = [n.strip() for n in navs[:4]]
                if current.get("name"): screens_data.append(current)

                if not screens_data:
                    screens_data = [{"name": s, "header": s, "line1": "Key Feature",
                                    "line2": "Supporting detail", "line3": "More info",
                                    "button": "Continue", "nav": ["Home","Search","Add","Profile"]}
                                   for s in wire_screens]

                def make_phone(s, accent):
                    name = s.get("name","Screen")
                    header = s.get("header", name)[:30]
                    l1 = s.get("line1","")[:50]
                    l2 = s.get("line2","")[:60]
                    l3 = s.get("line3","")[:50]
                    btn = s.get("button","Continue")[:25]
                    nav = s.get("nav", ["Home","Search","Add","Profile"])
                    icons = ["\U0001f3e0","\U0001f50d","\U00002795","\U0001f464"]
                    nav_html = "".join([
                        f'<div style="text-align:center;flex:1;font-size:10px;color:{"#fff" if i==0 else "rgba(255,255,255,0.5)"}"><div style="font-size:15px">{icons[i] if i<4 else "●"}</div>{n[:8]}</div>'
                        for i,n in enumerate(nav[:4])])
                    return f"""
<div style="margin:0 auto 3rem auto;width:280px;">
  <div style="text-align:center;font-size:12px;font-weight:700;color:#374151;
    margin-bottom:10px;letter-spacing:0.5px;text-transform:uppercase">{name}</div>
  <div style="background:#1C1C1E;border-radius:36px;padding:10px;
    box-shadow:0 20px 50px rgba(0,0,0,0.25);">
    <div style="background:#fff;border-radius:28px;overflow:hidden;height:560px;
      display:flex;flex-direction:column;">
      <div style="background:{accent};padding:8px 16px;display:flex;justify-content:space-between">
        <span style="color:#fff;font-size:11px;font-weight:600">9:41 AM</span>
        <span style="color:#fff;font-size:11px">●●▐</span>
      </div>
      <div style="background:linear-gradient(135deg,{accent},{accent}CC);padding:14px 16px 20px">
        <div style="color:#fff;font-size:16px;font-weight:800">{header}</div>
      </div>
      <div style="flex:1;padding:14px;background:#F8F9FA;display:flex;flex-direction:column;gap:10px;overflow:hidden">
        <div style="background:#fff;border-radius:12px;padding:14px;box-shadow:0 1px 4px rgba(0,0,0,0.08)">
          <div style="font-size:12px;font-weight:700;color:#111;margin-bottom:5px">{l1}</div>
          <div style="font-size:11px;color:#6B7280">{l2}</div>
        </div>
        <div style="background:#fff;border-radius:12px;padding:14px;box-shadow:0 1px 4px rgba(0,0,0,0.08)">
          <div style="font-size:12px;font-weight:700;color:#111;margin-bottom:5px">{l3}</div>
          <div style="font-size:11px;color:#6B7280">Tap to explore more</div>
        </div>
        <div style="background:linear-gradient(135deg,{accent},{accent}AA);
          border-radius:12px;padding:12px;text-align:center;
          color:#fff;font-size:13px;font-weight:700;margin-top:auto">{btn}</div>
      </div>
      <div style="background:#fff;border-top:1px solid #F3F4F6;padding:8px 0;display:flex">
        {nav_html}
      </div>
    </div>
  </div>
</div>"""

                screens_html = "".join([make_phone(s, accent) for s in screens_data])
                html_clean = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>{wire_product} Wireframes</title>
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:system-ui,sans-serif;background:#F0F2F5;padding:2rem}}
h1{{text-align:center;font-size:1.4rem;font-weight:800;color:#111;margin-bottom:.3rem}}
p{{text-align:center;font-size:.72rem;color:#9CA3AF;margin-bottom:2rem;
  letter-spacing:1px;text-transform:uppercase}}</style></head>
<body><h1>🗺️ {wire_product}</h1>
<p>Generated by Jay Manral's AI Product Planning Workflow</p>
{screens_html}</body></html>"""

            st.success("✅ Wireframes Generated!")
            st.components.v1.html(html_clean, height=750, scrolling=True)
            st.download_button("📥 Download Wireframe HTML", html_clean,
                file_name=f"Wireframe_{wire_product.replace(' ','_')}.html",
                mime="text/html")
            st.caption("💡 Download karke browser mein open karo full view ke liye!")

# ── ROADMAP GENERATOR ──────────────────────────────────────
elif mod == "📅 Roadmap Generator":
        st.markdown('<div class="mod-header">📅 Product Roadmap Generator</div>', unsafe_allow_html=True)
        st.markdown('<div class="mod-sub">Quarter-by-quarter roadmap with owners and success metrics</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            road_product = st.text_input("Product Name", placeholder="e.g. AI Expense Tracker")
            road_features = st.text_area("Core Features (from PRD/MoSCoW)", placeholder="Paste your feature list here", height=100)
        with col2:
            road_goal = st.selectbox("Primary Goal", ["Acquisition","Retention","Revenue","Engagement","Cost Reduction"])
            road_team = st.selectbox("Team Size", ["Solo (1-2)","Small (3-5)","Medium (6-15)","Large (15+)"])
            road_horizon = st.selectbox("Roadmap Horizon", ["6 Months (2 Quarters)","1 Year (4 Quarters)","18 Months (6 Quarters)"])

        if st.button("📅 Generate Roadmap", type="primary"):
            with st.spinner("Building roadmap..."):
                result = ai(f"""Senior PM creating product roadmap.
Product: {road_product} | Goal: {road_goal} | Team: {road_team}
Features: {road_features} | Horizon: {road_horizon}

Generate quarterly roadmap:
For each quarter:
QUARTER X — THEME: [Quarter theme e.g. "Foundation"]
├── [Feature/Initiative] | Owner: [Role] | Outcome: [Metric]
├── [Feature/Initiative] | Owner: [Role] | Outcome: [Metric]
└── [Feature/Initiative] | Owner: [Role] | Outcome: [Metric]
Quarter Goal: [What success looks like]
Key Risk: [Main risk this quarter]

After roadmap:
DEPENDENCIES MAP: Which features depend on other features
SUCCESS MILESTONES: Key checkpoints across the roadmap
RESOURCE REQUIREMENTS: Team/skills needed per quarter

Format cleanly. Make it realistic for {road_team} team.""", 2000)
            st.success("✅ Roadmap Generated!")
            st.markdown(result)
            st.download_button("📥 Download", result, file_name=f"Roadmap_{road_product}.txt", mime="text/plain")

# ── JIRA EXPORT ────────────────────────────────────────────
elif mod == "🎫 Jira Export":
        st.markdown('<div class="mod-header">🎫 Jira Ticket Generator & Export</div>', unsafe_allow_html=True)
        st.markdown('<div class="mod-sub">Generate Epics → Stories → Tasks → Export CSV for Jira import</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            jira_product = st.text_input("Product Name", placeholder="e.g. AI Expense Tracker")
            jira_features = st.text_area("Features/PRD Summary", placeholder="Paste your feature list or PRD summary", height=100)
        with col2:
            jira_sprint = st.selectbox("Sprint Duration", ["1 Week","2 Weeks","3 Weeks","4 Weeks"])
            jira_team = st.multiselect("Team Roles", ["Frontend","Backend","Design","QA","DevOps","Data"], default=["Frontend","Backend","Design"])
            jira_num_epics = st.selectbox("Number of Epics", ["2","3","4","5"])

        if st.button("🎫 Generate Jira Tickets", type="primary"):
            with st.spinner("Generating tickets..."):
                result = ai(f"""Senior PM generating Jira tickets.
Product: {jira_product} | Sprint: {jira_sprint} | Team: {', '.join(jira_team)}
Features: {jira_features}

Generate {jira_num_epics} epics with full breakdown:

EPIC [N]: [Epic Name] | Priority: High/Med/Low | Quarter: Q1/Q2
Description: [1-2 line epic description]

  STORY [N.1]: [Story title] | Points: [1/2/3/5/8] | Priority: | Assignee: [Role]
  As a [user], I want [action] so that [benefit]
TASK 1: [Specific dev task] | Hours: X | Role: Frontend/Backend/Design
TASK 2: [Specific dev task] | Hours: X | Role:
TASK 3: [Specific dev task] | Hours: X | Role:

  STORY [N.2]: [Story title] | Points: | Priority: | Assignee:
TASK 1, 2, 3...

After tickets:
SPRINT PLAN: Which stories fit in Sprint 1 ({jira_sprint})
TOTAL STORY POINTS: X
VELOCITY ASSUMPTION: X points per sprint""", 2500)

                st.success("✅ Jira Tickets Generated!")
                st.markdown(result)

                rows = [["Issue Type","Epic Link","Summary","Story Points","Priority","Assignee","Description"]]
                current_epic = ""
                for line in result.split("\n"):
                    line = line.strip()
                    if line.startswith("EPIC"):
                        current_epic = line.replace("EPIC","").split("|")[0].strip()[:50]
                        rows.append(["Epic","",current_epic,"","High","",""])
                    elif line.startswith("STORY"):
                        parts = line.split("|")
                        title = parts[0].replace("STORY","").strip()[:60]
                        pts = next((p.strip().replace("Points:","").strip() for p in parts if "Points" in p), "3")
                        pri = next((p.strip().replace("Priority:","").strip() for p in parts if "Priority" in p), "Medium")
                        rows.append(["Story", current_epic, title, pts, pri, "", ""])
                    elif line.startswith("TASK"):
                        task = line.replace("TASK","").replace("1:","").replace("2:","").replace("3:","").strip()[:60]
                        rows.append(["Task", current_epic, task, "1", "Medium", "", ""])

                buf = io.StringIO()
                csv.writer(buf).writerows(rows)
                st.download_button("📥 Export Jira CSV", buf.getvalue(),
                                  file_name=f"Jira_{jira_product}.csv", mime="text/csv")
                st.info("💡 Import this CSV in Jira: Project Settings → Import → CSV")

# ── FALLBACK ──
else:
    st.info("👆 Select a module from the sidebar to get started!")