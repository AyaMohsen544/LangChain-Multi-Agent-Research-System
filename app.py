import time
import streamlit as st
from src.agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Syne:wght@600;700;800&family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;700&display=swap');

:root {
    --bg-top: #f7f4fc;
    --bg-bottom: #efe9f9;
    --surface: #ffffff;
    --surface-soft: #faf8ff;
    --border: #ddd2ef;
    --text-main: #241c33;
    --text-muted: #5a4e70;
    --accent: #7c5cbf;
    --accent-dark: #5f419e;
    --success-bg: #eef8f1;
    --success-border: #b8dec4;
    --success-text: #246b43;
}

/* Base & Streamlit text overrides (fixes invisible/low-contrast text) */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background:
        radial-gradient(circle at 10% 5%, rgba(167, 139, 218, 0.22) 0%, transparent 32%),
        radial-gradient(circle at 90% 90%, rgba(128, 99, 181, 0.16) 0%, transparent 32%),
        linear-gradient(135deg, var(--bg-top), var(--bg-bottom)) !important;
    color: var(--text-main) !important;
    font-family: 'DM Sans', sans-serif;
}

.stApp p,
.stApp li,
.stApp span,
.stApp label,
.stApp div,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4 {
    color: var(--text-main);
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    padding: 2rem 3rem 4rem;
    max-width: 1200px;
}

/* Hero */
.hero {
    text-align: center;
    padding: 2.5rem 0 1.75rem;
}

.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: var(--accent-dark) !important;
    margin-bottom: 0.75rem;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.6rem, 5.5vw, 4.5rem);
    font-weight: 700;
    color: var(--text-main) !important;
    line-height: 1.1;
    margin: 0 0 0.9rem;
}

.hero h1 span {
    background: linear-gradient(135deg, #7c5cbf, #4f3587);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-sub {
    font-size: 1.05rem;
    color: var(--text-muted) !important;
    max-width: 580px;
    margin: 0 auto;
    line-height: 1.7;
}

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #cbbbe6, transparent);
    margin: 1.75rem 0;
}

/* Input card */
.input-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 1.75rem 2rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 8px 24px rgba(63, 42, 102, 0.08);
}

.stTextInput > div > div > input {
    background: var(--surface-soft) !important;
    border: 1.5px solid #c9b9e6 !important;
    border-radius: 12px !important;
    color: var(--text-main) !important;
    -webkit-text-fill-color: var(--text-main) !important;
    font-size: 1rem !important;
    padding: 0.8rem 1rem !important;
}

.stTextInput > div > div > input::placeholder {
    color: #7c7191 !important;
    -webkit-text-fill-color: #7c7191 !important;
    opacity: 1 !important;
}

.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(124, 92, 191, 0.18) !important;
}

.stTextInput > label {
    color: var(--accent-dark) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
}

/* Primary button */
.stButton > button {
    background: linear-gradient(135deg, #7c5cbf, #5f419e) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.8rem 1.4rem !important;
    box-shadow: 0 6px 16px rgba(95, 65, 158, 0.25) !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #6b4cb0, #4d3285) !important;
    transform: translateY(-1px);
}

/* Example chips */
.chip-row {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
    align-items: center;
    margin-bottom: 1.25rem;
}

.chip-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    color: var(--text-muted) !important;
    letter-spacing: 0.1em;
}

.chip {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 0.35rem 0.85rem;
    font-size: 0.78rem;
    color: var(--text-main) !important;
}

/* Section heading */
.section-heading {
    font-family: 'Playfair Display', serif;
    font-size: 1.55rem;
    font-weight: 700;
    color: var(--text-main) !important;
    margin: 1.5rem 0 1rem;
}

/* Pipeline cards */
.step-card {
    position: relative;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.15rem 1.4rem 1.15rem 1.65rem;
    margin-bottom: 0.85rem;
    box-shadow: 0 4px 14px rgba(63, 42, 102, 0.05);
    overflow: hidden;
}

.step-card::before {
    content: '';
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 5px;
    background: #d5c8ec;
}

.step-card.active {
    border-color: var(--accent);
    background: #f5f0ff;
}

.step-card.active::before {
    background: var(--accent);
}

.step-card.done {
    border-color: var(--success-border);
    background: var(--success-bg);
}

.step-card.done::before {
    background: #2e8555;
}

.step-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
}

.step-num {
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: var(--accent-dark) !important;
    font-weight: 500;
}

.step-title {
    font-weight: 700;
    font-size: 0.98rem;
    color: var(--text-main) !important;
}

.step-status {
    margin-left: auto;
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    font-weight: 500;
}

.status-waiting { color: #786d8c !important; }
.status-running { color: var(--accent-dark) !important; }
.status-done { color: var(--success-text) !important; }

.step-desc {
    font-size: 0.84rem;
    color: var(--text-muted) !important;
    margin-top: 0.3rem;
}

/* Raw result panels */
.result-panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.25rem 1.5rem;
    margin: 0.5rem 0 1rem;
}

.result-panel-title {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--accent-dark) !important;
    margin-bottom: 0.75rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #ece4f7;
}

.result-content {
    font-size: 0.92rem;
    line-height: 1.75;
    color: var(--text-main) !important;
    white-space: pre-wrap;
}

/* Panel headers (rendered cleanly above native st.markdown) */
.panel-banner {
    font-family: 'DM Mono', monospace;
    font-size: 0.78rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    font-weight: 500;
    padding: 0.9rem 1.25rem;
    border-radius: 14px 14px 0 0;
    margin-top: 1.25rem;
}

.panel-banner.purple {
    background: #f3edfc;
    color: var(--accent-dark) !important;
    border: 1px solid var(--border);
    border-bottom: none;
}

.panel-banner.green {
    background: var(--success-bg);
    color: var(--success-text) !important;
    border: 1px solid var(--success-border);
    border-bottom: none;
}

/* Expanders */
[data-testid="stExpander"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 14px !important;
    margin-bottom: 0.75rem;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary span {
    color: var(--text-main) !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.8rem !important;
}

/* Download button */
.stDownloadButton > button {
    background: var(--surface) !important;
    color: var(--accent-dark) !important;
    -webkit-text-fill-color: var(--accent-dark) !important;
    border: 1.5px solid #bfa9e3 !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    margin-top: 0.5rem;
}

.notice {
    font-family: 'DM Mono', monospace;
    font-size: 0.74rem;
    color: var(--text-muted) !important;
    text-align: center;
    margin-top: 3rem;
}
</style>
""", unsafe_allow_html=True)


# ── Helper: render a step card ────────────────────────────────────────────────
def step_card(num: str, title: str, state: str, desc: str = ""):
    status_map = {
        "waiting": ("WAITING", "status-waiting"),
        "running": ("● RUNNING", "status-running"),
        "done":    ("✓ DONE", "status-done"),
    }
    label, cls = status_map.get(state, ("", ""))
    card_cls = {"running": "active", "done": "done"}.get(state, "")
    desc_html = f'<div class="step-desc">{desc}</div>' if desc else ""

    st.markdown(f"""
    <div class="step-card {card_cls}">
        <div class="step-header">
            <span class="step-num">{num}</span>
            <span class="step-title">{title}</span>
            <span class="step-status {cls}">{label}</span>
        </div>
        {desc_html}
    </div>
    """, unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
for key in ("results", "running", "done"):
    if key not in st.session_state:
        st.session_state[key] = {} if key == "results" else False


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">Multi-Agent AI System</div>
    <h1>Researcher<span>Agent</span></h1>
    <p class="hero-sub">
        Four specialized AI agents collaborate — searching, scraping, writing,
        and critiquing — to deliver a polished research report on any topic.
    </p>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ── Layout: input left, pipeline right ───────────────────────────────────────
col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

with col_input:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Roadmap for AGI development in next 5 years",
        key="topic_input",
    )
    run_btn = st.button("⚡ Run Research Pipeline", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    examples = [
        "Future of LLM in Tech Industry",
        "All Latest AI Agents in 2026",
        "Roadmap for AGI development in next 5 years",
    ]
    chips_html = "".join(f'<span class="chip">{ex}</span>' for ex in examples)
    st.markdown(
        f'<div class="chip-row"><span class="chip-label">TRY →</span>{chips_html}</div>',
        unsafe_allow_html=True,
    )

with col_pipeline:
    st.markdown('<div class="section-heading">Pipeline</div>', unsafe_allow_html=True)
    r = st.session_state.results

    def s(step):
        if not r:
            return "waiting"
        steps = ["search", "reader", "writer", "critic"]
        if step in r:
            return "done"
        if st.session_state.running:
            for k in steps:
                if k not in r:
                    return "running" if k == step else "waiting"
        return "waiting"

    step_card("01", "Search Agent", s("search"), "Gathers recent web information")
    step_card("02", "Reader Agent", s("reader"), "Scrapes & extracts deep content")
    step_card("03", "Writer Chain", s("writer"), "Drafts the full research report")
    step_card("04", "Critic Chain", s("critic"), "Reviews & scores the report")


# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session