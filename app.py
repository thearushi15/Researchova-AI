import streamlit as st
import time
import html
 
from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain
)
 
 
# ============================================================
# PAGE CONFIG
# ============================================================
 
st.set_page_config(
    page_title="Researchova | AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)
 
 
# ============================================================
# CUSTOM CSS
# ============================================================
 
st.markdown("""
<style>
 
/* MAIN BACKGROUND */
 
.stApp {
    background: #0a0a0f;
    color: #ffffff;
    font-family: Arial, sans-serif;
}
 
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
 
/* HERO */
 
.hero {
    text-align: center;
    padding: 35px 10px 30px;
}
 
.hero-eyebrow {
    color: #ff9f45;
    font-size: 13px;
    letter-spacing: 3px;
    font-weight: 700;
    margin-bottom: 15px;
}
 
.hero h1 {
    color: #ffffff;
    font-size: clamp(40px, 6vw, 70px);
    font-weight: 800;
    margin: 0;
}
 
.hero h1 span {
    color: #ff8c32;
}
 
.hero-sub {
    color: #d1d5db;
    font-size: 17px;
    line-height: 1.8;
    max-width: 650px;
    margin: 20px auto;
}
 
/* DIVIDER */
 
.divider {
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        #ff8c32,
        transparent
    );
    margin: 25px 0;
}
 
/* SECTION HEADING */
 
.section-heading {
    color: #ffffff;
    font-size: 24px;
    font-weight: 700;
    margin-bottom: 20px;
}
 
/* INPUT LABEL */
 
.stTextInput label,
.stTextInput label p {
    color: #ff9f45 !important;
    font-size: 14px !important;
    font-weight: 700 !important;
    letter-spacing: 1px;
}
 
/* INPUT BOX */
 
.stTextInput input {
    background: #1c1c26 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #ff8c32 !important;
    border-radius: 10px !important;
    font-size: 16px !important;
    padding: 12px !important;
}
 
.stTextInput input::placeholder {
    color: #b8bdc9 !important;
    -webkit-text-fill-color: #b8bdc9 !important;
    opacity: 1 !important;
}
 
.stTextInput input:focus {
    border-color: #ffb366 !important;
    box-shadow: 0 0 0 3px rgba(255,140,50,0.2) !important;
}
 
/* MAIN BUTTON */
 
.stButton button[kind="primary"] {
    background: linear-gradient(
        135deg,
        #ff8c32,
        #ff5a1a
    ) !important;
 
    color: #111111 !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    padding: 12px !important;
}
 
.stButton button[kind="primary"] p {
    color: #111111 !important;
    font-weight: 800 !important;
}
 
.stButton button[kind="primary"]:hover {
    background: #ff9f45 !important;
}
 
/* EXAMPLE BUTTONS */
 
.stButton button[kind="secondary"] {
    background: #1c1c26 !important;
    color: #e5e7eb !important;
    border: 1px solid #454550 !important;
    border-radius: 8px !important;
}
 
.stButton button[kind="secondary"]:hover {
    border-color: #ff8c32 !important;
    color: #ff9f45 !important;
}
 
/* PIPELINE CARDS */
 
.step-card {
    background: #15151d;
    border: 1px solid #343440;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 15px;
    border-left: 4px solid #555565;
}
 
.step-card.active {
    background: #211b18;
    border-color: #ff8c32;
    border-left: 4px solid #ff8c32;
}
 
.step-card.done {
    background: #142019;
    border-color: #50c878;
    border-left: 4px solid #50c878;
}
 
.step-header {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
}
 
.step-num {
    color: #ff9f45;
    font-size: 13px;
    font-weight: 700;
}
 
.step-title {
    color: #ffffff;
    font-size: 16px;
    font-weight: 700;
}
 
.step-status {
    margin-left: auto;
    font-size: 12px;
    font-weight: 700;
}
 
.status-waiting {
    color: #aeb4c2;
}
 
.status-running {
    color: #ffa94d;
}
 
.status-done {
    color: #65e6a0;
}
 
.step-desc {
    color: #c7cbd4;
    font-size: 14px;
    margin-top: 10px;
    line-height: 1.6;
}
 
/* RESULTS */
 
.result-title {
    color: #ff9f45;
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 15px;
}
 
.result-content {
    color: #e5e7eb;
    font-size: 15px;
    line-height: 1.8;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}
 
/* REPORT */
 
.report-heading {
    color: #ff9f45;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 15px;
}
 
/* CRITIC */
 
.critic-heading {
    color: #65e6a0;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 15px;
}
 
/* MARKDOWN */
 
[data-testid="stMarkdownContainer"] {
    color: #e5e7eb;
}
 
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: #ffffff;
}
 
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #e5e7eb;
    line-height: 1.8;
}
 
[data-testid="stMarkdownContainer"] a {
    color: #ffad66;
}
 
/* EXPANDER */
 
[data-testid="stExpander"] {
    background: #15151d !important;
    border: 1px solid #343440 !important;
    border-radius: 10px !important;
}
 
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #ffffff !important;
}
 
/* DOWNLOAD BUTTON */
 
.stDownloadButton button {
    background: #ff8c32 !important;
    color: #111111 !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
}
 
.stDownloadButton button p {
    color: #111111 !important;
}
 
/* FOOTER */
 
.notice {
    text-align: center;
    color: #aeb4c2;
    font-size: 13px;
    margin-top: 40px;
}
 
/* MOBILE */
 
@media (max-width: 768px) {
 
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
 
    .hero h1 {
        font-size: 42px;
    }
 
    .hero-sub {
        font-size: 15px;
    }
}
 
</style>
""", unsafe_allow_html=True)
 
 
# ============================================================
# HELPER FUNCTIONS
# ============================================================
 
def step_card(num, title, state, desc=""):
 
    status_map = {
        "waiting": ("WAITING", "status-waiting"),
        "running": ("● RUNNING", "status-running"),
        "done": ("✓ DONE", "status-done")
    }
 
    label, status_class = status_map.get(
        state,
        ("WAITING", "status-waiting")
    )
 
    card_class = {
        "running": "active",
        "done": "done"
    }.get(state, "")
 
    card_html = (
        f'<div class="step-card {card_class}">'
        f'<div class="step-header">'
        f'<span class="step-num">{html.escape(str(num))}</span>'
        f'<span class="step-title">{html.escape(title)}</span>'
        f'<span class="step-status {status_class}">{label}</span>'
        f'</div>'
        f'<div class="step-desc">{html.escape(desc)}</div>'
        f'</div>'
    )
 
    st.markdown(
        card_html,
        unsafe_allow_html=True
    )
 
 
def get_step_state(step):
 
    results = st.session_state.results
 
    if step in results:
        return "done"
 
    if st.session_state.running:
 
        steps = [
            "search",
            "reader",
            "writer",
            "critic"
        ]
 
        for current_step in steps:
 
            if current_step not in results:
 
                if current_step == step:
                    return "running"
 
                return "waiting"
 
    return "waiting"
 
 
def extract_agent_output(response):
 
    messages = response.get("messages", [])
 
    if not messages:
        return "No response returned by the agent."
 
    content = messages[-1].content
 
    if isinstance(content, str):
        return content
 
    if isinstance(content, list):
 
        text_parts = []
 
        for item in content:
 
            if isinstance(item, dict):
 
                if item.get("type") == "text":
                    text_parts.append(item.get("text", ""))
 
            elif isinstance(item, str):
                text_parts.append(item)
 
        return "\n".join(text_parts)
 
    return str(content)
 
 
# ============================================================
# SESSION STATE
# ============================================================
 
if "results" not in st.session_state:
    st.session_state.results = {}
 
if "running" not in st.session_state:
    st.session_state.running = False
 
if "done" not in st.session_state:
    st.session_state.done = False
 
if "topic_input" not in st.session_state:
    st.session_state.topic_input = ""
 
if "error" not in st.session_state:
    st.session_state.error = None
 
 
# ============================================================
# HERO SECTION
# ============================================================
 
hero_html = (
    '<div class="hero">'
    '<div class="hero-eyebrow">MULTI-AGENT AI SYSTEM</div>'
    '<h1>Researcho<span>va</span></h1>'
    '<p class="hero-sub">'
    'Four specialized AI agents collaborate to search, '
    'analyze, write and review research information, '
    'delivering a clear and professional research report.'
    '</p>'
    '</div>'
    '<div class="divider"></div>'
)
 
st.markdown(
    hero_html,
    unsafe_allow_html=True
)
 
 
# ============================================================
# MAIN LAYOUT
# ============================================================
 
col_input, col_spacer, col_pipeline = st.columns(
    [5, 0.5, 4]
)
 
 
# ============================================================
# LEFT SIDE - RESEARCH INPUT
# ============================================================
 
with col_input:
 
    st.markdown(
        '<div class="section-heading">Start Your Research</div>',
        unsafe_allow_html=True
    )
 
    topic = st.text_input(
        "Research Topic",
        placeholder="Enter a topic, e.g. Artificial Intelligence",
        key="topic_input"
    )
 
    run_btn = st.button(
        "⚡ Run Research Pipeline",
        use_container_width=True,
        type="primary",
        disabled=st.session_state.running
    )
 
    st.markdown("")
 
    st.markdown(
        '<p style="color:#ff9f45;font-weight:700;">'
        'TRY THESE TOPICS'
        '</p>',
        unsafe_allow_html=True
    )
 
    examples = [
        "LLM agents 2025",
        "CRISPR gene editing",
        "Fusion energy progress"
    ]
 
    for index, example in enumerate(examples):
 
        if st.button(
            example,
            key=f"example_{index}",
            disabled=st.session_state.running
        ):
 
            st.session_state.topic_input = example
 
            st.rerun()
 
 
# ============================================================
# RIGHT SIDE - RESEARCH PIPELINE
# ============================================================
 
with col_pipeline:
 
    st.markdown(
        '<div class="section-heading">Research Pipeline</div>',
        unsafe_allow_html=True
    )
 
    step_card(
        "01",
        "Search Agent",
        get_step_state("search"),
        "Gathers recent and reliable web information"
    )
 
    step_card(
        "02",
        "Reader Agent",
        get_step_state("reader"),
        "Reads webpages and extracts useful information"
    )
 
    step_card(
        "03",
        "Writer Chain",
        get_step_state("writer"),
        "Creates a detailed and structured research report"
    )
 
    step_card(
        "04",
        "Critic Chain",
        get_step_state("critic"),
        "Reviews the report and provides feedback"
    )
 
 
# ============================================================
# START PIPELINE
# ============================================================
 
if run_btn:
 
    if not topic.strip():
 
        st.warning(
            "Please enter a research topic first."
        )
 
    else:
 
        st.session_state.results = {}
 
        st.session_state.running = True
 
        st.session_state.done = False
 
        st.session_state.error = None
 
        st.rerun()
 
 
# ============================================================
# EXECUTE RESEARCH PIPELINE
# ============================================================
 
if st.session_state.running and not st.session_state.done:
 
    topic_val = st.session_state.topic_input
 
    results = dict(st.session_state.results)
 
    try:
 
        # STEP 1 - SEARCH AGENT
 
        with st.spinner("🔍 Search Agent is working..."):
 
            search_agent = build_search_agent()
 
            search_response = search_agent.invoke({
                "messages": [
                    (
                        "user",
                        f"Find recent, reliable and detailed "
                        f"information about: {topic_val}"
                    )
                ]
            })
 
            results["search"] = extract_agent_output(
                search_response
            )
 
            st.session_state.results = dict(results)
 
        # STEP 2 - READER AGENT
 
        with st.spinner(
            "📄 Reader Agent is reading webpages..."
        ):
 
            reader_agent = build_reader_agent()
 
            reader_response = reader_agent.invoke({
                "messages": [
                    (
                        "user",
                        f"Based on the following search results "
                        f"about '{topic_val}', pick the most "
                        f"relevant URL and scrape it for deeper "
                        f"content.\n\n"
                        f"Search Results:\n"
                        f"{results['search'][:800]}"
                    )
                ]
            })
 
            results["reader"] = extract_agent_output(
                reader_response
            )
 
            st.session_state.results = dict(results)
 
        # STEP 3 - WRITER CHAIN
 
        with st.spinner(
            "✍️ Writer is generating the research report..."
        ):
 
            research_combined = (
                f"SEARCH RESULTS:\n"
                f"{results['search']}\n\n"
                f"DETAILED SCRAPED CONTENT:\n"
                f"{results['reader']}"
            )
 
            results["writer"] = writer_chain.invoke({
                "topic": topic_val,
                "research": research_combined
            })
 
            st.session_state.results = dict(results)
 
        # STEP 4 - CRITIC CHAIN
 
        with st.spinner(
            "🧐 Critic is reviewing the report..."
        ):
 
            results["critic"] = critic_chain.invoke({
                "report": results["writer"]
            })
 
            st.session_state.results = dict(results)
 
        st.session_state.running = False
 
        st.session_state.done = True
 
        st.rerun()
 
    except Exception as error:
 
        st.session_state.running = False
 
        st.session_state.error = str(error)
 
        st.rerun()
 
 
# ============================================================
# ERROR DISPLAY
# ============================================================
 
if st.session_state.error:
 
    st.error(
        "Research pipeline encountered an error."
    )
 
    with st.expander("View Error Details"):
 
        st.code(st.session_state.error)
 
 
# ============================================================
# RESULTS SECTION
# ============================================================
 
results = st.session_state.results
 
if results:
 
    st.markdown(
        '<div class="divider"></div>',
        unsafe_allow_html=True
    )
 
    st.markdown(
        '<div class="section-heading">Research Results</div>',
        unsafe_allow_html=True
    )
 
    # SEARCH RESULTS
 
    if "search" in results:
 
        with st.expander(
            "🔍 Search Agent Results",
            expanded=False
        ):
 
            st.markdown(
                '<div class="result-title">'
                'SEARCH AGENT OUTPUT'
                '</div>',
                unsafe_allow_html=True
            )
 
            search_text = html.escape(
                str(results["search"])
            )
 
            st.markdown(
                f'<div class="result-content">{search_text}</div>',
                unsafe_allow_html=True
            )
 
    # READER RESULTS
 
    if "reader" in results:
 
        with st.expander(
            "📄 Reader Agent Results",
            expanded=False
        ):
 
            st.markdown(
                '<div class="result-title">'
                'READER AGENT OUTPUT'
                '</div>',
                unsafe_allow_html=True
            )
 
            reader_text = html.escape(
                str(results["reader"])
            )
 
            st.markdown(
                f'<div class="result-content">{reader_text}</div>',
                unsafe_allow_html=True
            )
 
    # FINAL RESEARCH REPORT
 
    if "writer" in results:
 
        st.markdown(
            '<div class="section-heading">'
            'Final Research Report'
            '</div>',
            unsafe_allow_html=True
        )
 
        with st.container(border=True):
 
            st.markdown(
                '<div class="report-heading">'
                '📝 FINAL RESEARCH REPORT'
                '</div>',
                unsafe_allow_html=True
            )
 
            st.markdown(results["writer"])
 
            st.download_button(
                label="⬇ Download Research Report",
                data=results["writer"],
                file_name=(
                    f"research_report_{int(time.time())}.md"
                ),
                mime="text/markdown",
                use_container_width=True
            )
 
    # CRITIC FEEDBACK
 
    if "critic" in results:
 
        st.markdown(
            '<div class="section-heading">'
            'Research Evaluation'
            '</div>',
            unsafe_allow_html=True
        )
 
        with st.container(border=True):
 
            st.markdown(
                '<div class="critic-heading">'
                '🧐 CRITIC FEEDBACK'
                '</div>',
                unsafe_allow_html=True
            )
 
            st.markdown(results["critic"])
 
    if st.session_state.done:
 
        st.success(
            "Research completed successfully!"
        )
 
 
# ============================================================
# FOOTER
# ============================================================
 
footer_html = (
    '<div class="divider"></div>'
    '<div class="notice">'
    'Researchova | Powered by LangChain Multi-Agent Pipeline '
    '| Built with Streamlit'
    '</div>'
)
 
st.markdown(
    footer_html,
    unsafe_allow_html=True
)
 