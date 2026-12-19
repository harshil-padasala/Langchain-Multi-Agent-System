"""Modern Streamlit front end for the multi-agent research pipeline.

Run with:
    streamlit run app.py
"""

import os
import re
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Research AI | Multi-Agent Assistant",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# PIPELINE CONFIGURATION
# ---------------------------------------------------------

PIPELINE_STEPS = [
    (
        "01",
        "Search Agent",
        "🌐",
        "Finds relevant and recent information using Tavily Search.",
    ),
    (
        "02",
        "Reader Agent",
        "📖",
        "Scrapes and extracts valuable information from webpages.",
    ),
    (
        "03",
        "Writer Agent",
        "✍️",
        "Transforms gathered research into a structured report.",
    ),
    (
        "04",
        "Critic Agent",
        "🧠",
        "Evaluates the report and provides a quality score.",
    ),
]

REQUIRED_KEYS = {
    "Google Gemini": ("GOOGLE_API_KEY", "GEMINI_API_KEY"),
    "Tavily Search": ("TAVILY_API_KEY",),
}


def missing_api_keys():
    """Return services whose API keys are missing."""
    return [
        service
        for service, env_vars in REQUIRED_KEYS.items()
        if not any(os.getenv(var) for var in env_vars)
    ]


def to_text(content):
    """Normalize model output into a string."""
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))

        return "\n".join(parts)

    return "" if content is None else str(content)


def extract_score(feedback):
    """Extract critic score from feedback."""
    match = re.search(
        r"Score:\s*(\d+(?:\.\d+)?)\s*/\s*10",
        feedback,
        re.IGNORECASE,
    )

    return f"{match.group(1)}/10" if match else None


def run_pipeline(topic):
    """Execute the research pipeline."""
    from src.pipelines.pipelines import run_reasearch_pipeline

    state = run_reasearch_pipeline(topic)

    return {key: to_text(value) for key, value in state.items()}


# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    /* Main application background */

    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(
                ellipse at 15% 0%,
                rgba(56, 189, 248, 0.10),
                transparent 35%
            ),
            radial-gradient(
                ellipse at 90% 10%,
                rgba(139, 92, 246, 0.10),
                transparent 35%
            ),
            #0B1120;

        color: #E5E7EB;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* Sidebar */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #111827 0%,
            #0B1120 100%
        );

        border-right: 1px solid rgba(255,255,255,0.08);
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #CBD5E1;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #F8FAFC;
    }

    /* Typography */

    h1, h2, h3 {
        color: #F8FAFC !important;
        letter-spacing: -0.6px;
    }

    p, li, label {
        color: #CBD5E1;
    }

    /* Hero section */

    .hero {
        padding: 32px 34px;
        border-radius: 22px;
        border: 1px solid rgba(148,163,184,0.17);

        background: linear-gradient(
            120deg,
            rgba(30,41,59,0.95),
            rgba(15,23,42,0.90)
        );

        box-shadow: 0 15px 45px rgba(0,0,0,0.18);
        margin-bottom: 28px;
    }

    .hero-label {
        display: inline-block;
        color: #7DD3FC;
        background: rgba(14,165,233,0.12);
        border: 1px solid rgba(56,189,248,0.22);
        padding: 6px 12px;
        border-radius: 30px;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.2px;
        margin-bottom: 15px;
    }

    .hero-title {
        font-size: 36px;
        line-height: 1.2;
        font-weight: 800;
        color: #F8FAFC;
        margin-bottom: 12px;
    }

    .hero-description {
        font-size: 15px;
        line-height: 1.7;
        color: #94A3B8;
        max-width: 750px;
    }

    /* Agent cards */

    ./* Agent cards */

.agent-card {
    width: 100%;
    min-height: 220px;
    height: auto;
    box-sizing: border-box;

    padding: 22px 18px;
    border-radius: 16px;

    background: linear-gradient(
        145deg,
        rgba(30,41,59,0.95),
        rgba(15,23,42,0.95)
    );

    border: 1px solid rgba(148,163,184,0.15);

    display: flex;
    flex-direction: column;

    overflow: hidden;
    transition: all 0.25s ease;
}

.agent-card:hover {
    border-color: rgba(56,189,248,0.5);
    transform: translateY(-3px);
}

.agent-number {
    font-size: 11px;
    color: #64748B;
    font-weight: 700;
    letter-spacing: 1px;
}

.agent-icon {
    font-size: 25px;
    margin: 12px 0;
}

.agent-title {
    font-size: 15px;
    font-weight: 700;
    color: #F1F5F9;
    margin-bottom: 10px;

    overflow-wrap: break-word;
    line-height: 1.4;
}

.agent-description {
    font-size: 12px;
    line-height: 1.7;
    color: #94A3B8;

    white-space: normal;
    overflow-wrap: anywhere;
    word-break: normal;
}

    /* General containers */

    [data-testid="stVerticalBlockBorderWrapper"] {
        border-color: rgba(148,163,184,0.16) !important;
        border-radius: 17px !important;
        background: rgba(15,23,42,0.55);
    }

    /* Input fields */

    [data-testid="stTextInput"] input {
        background: #111C30 !important;
        border: 1px solid #334155 !important;
        color: #F8FAFC !important;
        border-radius: 11px !important;
        padding: 13px !important;
    }

    [data-testid="stTextInput"] input:focus {
        border-color: #38BDF8 !important;
        box-shadow: 0 0 0 1px #38BDF8 !important;
    }

    /* Buttons */

    .stButton button,
    .stDownloadButton button,
    [data-testid="stFormSubmitButton"] button {
        border-radius: 10px !important;
        font-weight: 700 !important;
        min-height: 43px;
        transition: all 0.2s ease;
    }

    [data-testid="stFormSubmitButton"] button {
        background: linear-gradient(
            90deg,
            #0284C7,
            #6366F1
        ) !important;

        color: white !important;
        border: none !important;
    }

    [data-testid="stFormSubmitButton"] button:hover {
        box-shadow: 0 5px 22px rgba(56,189,248,0.25);
        transform: translateY(-1px);
    }

    /* Tabs */

    [data-baseweb="tab-list"] {
        gap: 12px;
        border-bottom: 1px solid rgba(148,163,184,0.15);
    }

    [data-baseweb="tab"] {
        color: #94A3B8;
        font-weight: 600;
    }

    [aria-selected="true"][data-baseweb="tab"] {
        color: #38BDF8 !important;
    }

    /* Metrics */

    [data-testid="stMetric"] {
        background: rgba(15,23,42,0.75);
        padding: 18px;
        border-radius: 14px;
        border: 1px solid rgba(148,163,184,0.14);
    }

    [data-testid="stMetricLabel"] {
        color: #94A3B8 !important;
    }

    [data-testid="stMetricValue"] {
        color: #38BDF8 !important;
    }

    /* Sidebar pipeline steps */

    .sidebar-step {
        padding: 12px;
        border-radius: 10px;
        border: 1px solid rgba(148,163,184,0.12);
        background: rgba(30,41,59,0.55);
        margin-bottom: 9px;
    }

    .sidebar-step-title {
        color: #E2E8F0;
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 4px;
    }

    .sidebar-step-description {
        color: #94A3B8;
        font-size: 11px;
        line-height: 1.5;
    }

    .section-caption {
        color: #64748B;
        font-size: 12px;
        letter-spacing: 1px;
        font-weight: 700;
        text-transform: uppercase;
    }

    .footer {
        text-align: center;
        color: #64748B;
        font-size: 12px;
        padding-top: 32px;
        padding-bottom: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

missing = missing_api_keys()

with st.sidebar:
    st.markdown(
        """
        <div style="padding: 12px 0 25px 0;">
            <div style="font-size: 27px; font-weight: 800; color: #F8FAFC;">
                🔎 Research<span style="color:#38BDF8;">AI</span>
            </div>
            <div style="font-size: 11px; color: #64748B;
                        letter-spacing: 2px; margin-top: 5px;">
                MULTI-AGENT RESEARCH SYSTEM
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### ⚙️ Pipeline Architecture")

    for number, (step_number, name, emoji, description) in enumerate(
        PIPELINE_STEPS,
        start=1,
    ):
        st.markdown(
            f"""
            <div class="sidebar-step">
                <div class="sidebar-step-title">
                    {emoji} &nbsp; {number}. {name}
                </div>
                <div class="sidebar-step-description">
                    {description}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    st.markdown("### 🔑 API Configuration")

    for service, env_vars in REQUIRED_KEYS.items():
        configured = any(os.getenv(var) for var in env_vars)

        if configured:
            st.markdown(
                f"""
                <div style="padding:9px 0;">
                    <span style="color:#34D399;">●</span>
                    <span style="color:#E2E8F0; font-size:13px;">
                        {service}
                    </span>
                    <span style="float:right; color:#34D399; font-size:11px;">
                        Connected
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div style="padding:9px 0;">
                    <span style="color:#F87171;">●</span>
                    <span style="color:#E2E8F0; font-size:13px;">
                        {service}
                    </span>
                    <span style="float:right; color:#F87171; font-size:11px;">
                        Missing
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    if missing:
        st.warning("Add your missing API keys to the `.env` file and restart the app.")
    else:
        st.success("All API services are configured.")

    st.divider()

    if st.session_state.get("result"):
        st.markdown("### 🗂️ Workspace")

        if st.button(
            "🗑️ Clear research results",
            use_container_width=True,
        ):
            st.session_state.pop("result", None)
            st.session_state.pop("topic", None)
            st.rerun()

    st.markdown(
        """
        <div style="padding-top:35px; color:#475569;
                    font-size:11px; text-align:center;">
            POWERED BY GEMINI + TAVILY
            <br><br>
            Multi-Agent Research Assistant
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# MAIN HERO SECTION
# ---------------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <div class="hero-label">
            ✨ INTELLIGENT RESEARCH WORKSPACE
        </div>

        <div class="hero-title">
            Turn complex questions into<br>
            <span style="color:#38BDF8;">
                structured research.
            </span>
        </div>

        <div class="hero-description">
            Your AI research team works together to discover sources,
            extract information, generate detailed reports and evaluate
            research quality — all in one workspace.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# PIPELINE VISUALIZATION
# ---------------------------------------------------------

st.markdown(
    '<div class="section-caption">YOUR AI RESEARCH TEAM</div>',
    unsafe_allow_html=True,
)

st.markdown("### Four agents. One research workflow.")

columns = st.columns(4, gap="medium")

for col, (number, name, emoji, description) in zip(
    columns,
    PIPELINE_STEPS,
):
    with col:
        st.markdown(
            f"""
            <div class="agent-card">
                <div class="agent-number">AGENT {number}</div>
                <div class="agent-icon">{emoji}</div>
                <div class="agent-title">{name}</div>
                <div class="agent-description">
                    {description}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------------------------------------------------------
# RESEARCH INPUT
# ---------------------------------------------------------

st.markdown("")
st.markdown("### 🚀 Start a new research project")

with st.container(border=True):
    st.markdown(
        """
        <div style="margin-bottom:15px;">
            <div style="font-size:18px; font-weight:700; color:#F8FAFC;">
                What would you like to research?
            </div>
            <div style="font-size:13px; color:#94A3B8; margin-top:5px;">
                Enter a topic and let your AI agents do the research.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("research_form"):
        topic = st.text_input(
            "Research topic",
            placeholder=("e.g. Latest advances in solid-state batteries"),
        )

        submitted = st.form_submit_button(
            "✨  Generate Research Report",
            type="primary",
            use_container_width=True,
            disabled=bool(missing),
        )

        if missing:
            st.caption("Configure your API keys in the sidebar to enable research.")


# ---------------------------------------------------------
# RUN RESEARCH PIPELINE
# ---------------------------------------------------------

if submitted:
    topic = topic.strip()

    if not topic:
        st.warning("Please enter a research topic.")
    else:
        with st.status(
            "Your AI research team is working...",
            expanded=True,
        ) as status:
            st.markdown(f"**Research topic:** {topic}")

            st.markdown("#### Research workflow")

            for number, (step_number, name, emoji, description) in enumerate(
                PIPELINE_STEPS,
                start=1,
            ):
                st.write(f"{emoji} **{number}. {name}** — {description}")

            try:
                with st.spinner("Searching, reading, writing and reviewing..."):
                    result = run_pipeline(topic)

            except Exception as exc:
                status.update(
                    label="Research pipeline failed",
                    state="error",
                    expanded=True,
                )

                st.error(f"An error occurred while running the pipeline: {exc}")
                st.exception(exc)

            else:
                st.session_state["result"] = result
                st.session_state["topic"] = topic

                status.update(
                    label="Research completed successfully!",
                    state="complete",
                    expanded=False,
                )

                st.success("Your research report is ready. Explore the results below.")


# ---------------------------------------------------------
# RESULTS DASHBOARD
# ---------------------------------------------------------

result = st.session_state.get("result")

if result:
    topic = st.session_state.get("topic", "")

    report = result.get("report", "")
    feedback = result.get("feedback", "")
    search_results = result.get("search_results", "")
    scraped_content = result.get("scraped_content", "")

    st.divider()

    # Results heading

    st.markdown(
        f"""
        <div style="padding:10px 0 15px 0;">
            <div class="section-caption">RESEARCH OUTPUT</div>
            <div style="font-size:27px; font-weight:800;
                        color:#F8FAFC; margin-top:8px;">
                📊 Research Results
            </div>
            <div style="font-size:14px; color:#94A3B8;
                        margin-top:6px;">
                Topic: {topic}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Metrics

    score = extract_score(feedback)

    metric1, metric2 = st.columns([1, 2])

    with metric1:
        if score:
            st.metric(
                label="🧠 Critic Quality Score",
                value=score,
            )
        else:
            st.metric(
                label="🧠 Critic Review",
                value="Completed",
            )

    with metric2:
        st.metric(
            label="📝 Report Status",
            value="Generated",
        )

    # Results tabs

    report_tab, critic_tab, search_tab, scraped_tab = st.tabs(
        [
            "📄 Research Report",
            "🧠 Critic Feedback",
            "🌐 Search Results",
            "📖 Scraped Content",
        ]
    )

    # ---------------------------------------------
    # Report tab
    # ---------------------------------------------

    with report_tab:
        st.markdown("### 📄 Generated Research Report")

        if report:
            with st.container(border=True):
                st.markdown(report)

            slug = (
                re.sub(
                    r"[^a-z0-9]+",
                    "-",
                    topic.lower(),
                ).strip("-")[:50]
                or "research-report"
            )

            st.markdown("")

            st.download_button(
                label="⬇️ Download Research Report",
                data=f"# {topic}\n\n{report}\n",
                file_name=(f"{slug}-{datetime.now():%Y%m%d-%H%M}.md"),
                mime="text/markdown",
                use_container_width=True,
            )

        else:
            st.info("No research report was generated.")

    # ---------------------------------------------
    # Critic feedback tab
    # ---------------------------------------------

    with critic_tab:
        st.markdown("### 🧠 Research Quality Evaluation")

        if feedback:
            with st.container(border=True):
                st.markdown(feedback)

        else:
            st.info("No critic feedback is available.")

    # ---------------------------------------------
    # Search results tab
    # ---------------------------------------------

    with search_tab:
        st.markdown("### 🌐 Tavily Search Results")

        st.caption("Information retrieved by the Search Agent.")

        if search_results:
            with st.container(border=True):
                st.markdown(search_results)

        else:
            st.info("No search results are available.")

    # ---------------------------------------------
    # Scraped content tab
    # ---------------------------------------------

    with scraped_tab:
        st.markdown("### 📖 Extracted Webpage Content")

        st.caption("Content retrieved by the Reader Agent using BeautifulSoup.")

        if scraped_content:
            with st.container(border=True):
                st.markdown(scraped_content)

        else:
            st.info("No scraped content is available.")


# ---------------------------------------------------------
# EMPTY STATE
# ---------------------------------------------------------

else:
    st.markdown("")

    with st.container(border=True):
        st.markdown(
            """
            <div style="text-align:center; padding:35px 15px;">
                <div style="font-size:42px;">🔬</div>

                <div style="font-size:20px; font-weight:700;
                            color:#F8FAFC; margin-top:12px;">
                    Your research workspace is ready
                </div>

                <div style="font-size:13px; color:#94A3B8;
                            margin-top:10px; line-height:1.8;">
                    Enter a research topic above to get started.
                    <br>
                    Your AI agents will handle searching, reading,
                    writing and reviewing.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown(
    """
    <div class="footer">
        BUILT WITH ❤️ USING STREAMLIT, GEMINI & TAVILY
        <br>
        Multi-Agent AI Research Assistant
    </div>
    """,
    unsafe_allow_html=True,
)
