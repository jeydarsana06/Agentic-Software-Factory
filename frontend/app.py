import json
import os
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
GENERATED_PROJECTS_DIR = PROJECT_ROOT / "generated_projects"
REPORTS_DIR = PROJECT_ROOT / "reports"

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

load_dotenv(PROJECT_ROOT / ".env")

AGENTS = [
    {
        "name": "Requirements Analyst",
        "responsibility": "Analyzes the request and creates a software requirements specification.",
    },
    {
        "name": "Software Architect",
        "responsibility": "Designs the application structure and technical approach.",
    },
    {
        "name": "Developer",
        "responsibility": "Generates application source code and project files.",
    },
    {
        "name": "Testing Engineer",
        "responsibility": "Runs the generated project's automated tests.",
    },
    {
        "name": "Debugging Agent",
        "responsibility": "Diagnoses test failures and supports a focused fix.",
    },
    {
        "name": "Documentation Agent",
        "responsibility": "Creates project documentation for the generated application.",
    },
]

STAGE_TO_AGENT = {
    "Requirements Analysis": "Requirements Analyst",
    "Architecture Design": "Software Architect",
    "Project Directory Preparation": None,
    "Code Generation": "Developer",
    "Application Testing": "Testing Engineer",
    "Debugging and Retesting": "Debugging Agent",
    "Documentation Generation": "Documentation Agent",
}


def get_latest_report():
    if not REPORTS_DIR.exists():
        return None

    report_files = [
        path for path in REPORTS_DIR.glob("*_report_*.json")
        if path.is_file()
    ]
    if not report_files:
        return None

    latest = max(report_files, key=lambda path: path.stat().st_mtime)
    try:
        return json.loads(latest.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def get_report_paths(report_data):
    if not report_data:
        return None, None

    project_name = report_data.get("project_name")
    candidates = sorted(
        REPORTS_DIR.glob("*.md") if REPORTS_DIR.exists() else [],
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )

    markdown_path = None
    for path in candidates:
        if project_name and project_name in path.name:
            markdown_path = path
            break
    if markdown_path is None and candidates:
        markdown_path = candidates[0]

    json_path = None
    if REPORTS_DIR.exists():
        json_candidates = sorted(
            REPORTS_DIR.glob("*.json"),
            key=lambda path: path.stat().st_mtime,
            reverse=True,
        )
        for path in json_candidates:
            if project_name and project_name in path.name:
                json_path = path
                break
        if json_path is None and json_candidates:
            json_path = json_candidates[0]

    return markdown_path, json_path


def get_safe_project_files(report_data):
    if not report_data:
        return None, []

    project_name = report_data.get("project_name")
    project_directory = GENERATED_PROJECTS_DIR / project_name if project_name else None
    if not project_directory or not project_directory.exists():
        return project_directory, []

    excluded_names = {".env", ".pytest_cache", "__pycache__"}
    excluded_suffixes = {".pyc", ".pyo"}
    files = []
    for path in project_directory.rglob("*"):
        if not path.is_file():
            continue
        if any(part in excluded_names for part in path.parts):
            continue
        if path.suffix.lower() in excluded_suffixes:
            continue
        if path.name.startswith(".env"):
            continue
        files.append(path)

    return project_directory, sorted(files, key=lambda path: str(path.relative_to(project_directory)).lower())


def friendly_error(error):
    text = str(error).lower()
    if "api key" in text or "gemini_api_key" in text:
        return "Gemini API key is missing. Add GEMINI_API_KEY to the project environment."
    if "429" in text or "resource exhausted" in text or "quota" in text:
        return "The Gemini API quota was reached. Wait and retry, or verify the account quota."
    if "503" in text or "502" in text or "504" in text or "unavailable" in text:
        return "The Gemini API is temporarily unavailable. Please retry."
    if "401" in text or "403" in text or "permission" in text:
        return "The Gemini API rejected the request. Verify the API configuration."
    if "404" in text:
        return "The configured Gemini service was not available."
    return "The workflow could not be completed. Review the latest execution report for details."


st.set_page_config(
    page_title="Agentic Software Factory",
    page_icon="A",
    layout="wide",
)

st.markdown(
    """
    <style>
    :root {
        --background: #FFF8F3;
        --secondary: #F5E8DF;
        --sandalwood: #B88768;
        --deep: #80563F;
        --peach: #E9A08B;
        --soft-peach: #F6C7B5;
        --text: #352821;
        --secondary-text: #806D63;
        --border: #E6D3C7;
        --success: #71866A;
        --error: #B75D52;
    }
    .stApp { background: var(--background); color: var(--text); }
    .block-container { max-width: 1180px; padding-top: 2rem; padding-bottom: 2rem; }
    h1, h2, h3, h4, p, span, label { color: var(--text); }
    .header-shell {
        display: flex; justify-content: space-between; align-items: center;
        border-bottom: 1px solid var(--border); padding-bottom: 1.25rem; margin-bottom: 1.5rem;
    }
    .brand-title { font-size: 2rem; font-weight: 760; letter-spacing: 0.06em; margin: 0; }
    .brand-subtitle { color: var(--secondary-text); margin-top: 0.25rem; }
    .status-pill {
        border: 1px solid var(--border); background: white; border-radius: 999px;
        padding: 0.55rem 0.9rem; font-weight: 700; color: var(--deep);
        box-shadow: 0 4px 16px rgba(128,86,63,0.07);
    }
    .status-running { background: #FFF1EB; color: var(--deep); }
    .status-completed { background: #EDF2EA; color: var(--success); }
    .status-failed { background: #FBEAE7; color: var(--error); }
    .panel {
        background: rgba(255,255,255,0.82); border: 1px solid var(--border);
        border-radius: 18px; padding: 1.25rem; box-shadow: 0 10px 30px rgba(128,86,63,0.06);
        margin-bottom: 1.25rem;
    }
    .section-title { font-size: 1.25rem; font-weight: 750; margin-bottom: 0.9rem; }
    .agent-card {
        min-height: 156px; background: white; border: 1px solid var(--border);
        border-radius: 14px; padding: 1rem; margin-bottom: 0.55rem;
        box-shadow: 0 5px 18px rgba(128,86,63,0.05);
    }
    .agent-card strong { display: block; margin-bottom: 0.45rem; }
    .agent-responsibility { min-height: 54px; color: var(--secondary-text); font-size: 0.88rem; }
    .agent-status { display: inline-block; margin-top: 0.65rem; border-radius: 999px;
        padding: 0.28rem 0.55rem; background: var(--secondary); color: var(--secondary-text);
        font-size: 0.78rem; font-weight: 700; }
    .agent-status.completed { background: #EDF2EA; color: var(--success); }
    .agent-status.failed { background: #FBEAE7; color: var(--error); }
    .agent-status.running { background: #FFF1EB; color: var(--deep); }
    .agent-status.skipped { background: #F2ECE7; color: var(--secondary-text); }
    .metric-card {
        background: white; border: 1px solid var(--border); border-radius: 14px;
        padding: 1rem; min-height: 92px;
    }
    .metric-label { color: var(--secondary-text); font-size: 0.82rem; }
    .metric-value { color: var(--text); font-size: 1.25rem; font-weight: 760; margin-top: 0.35rem; }
    .footer { border-top: 1px solid var(--border); text-align: center; color: var(--secondary-text);
        padding-top: 1.2rem; margin-top: 2rem; }
    div[data-testid="stButton"] button {
        background: var(--deep); color: white; border: none; border-radius: 10px;
        min-height: 48px; font-weight: 750; box-shadow: 0 8px 18px rgba(128,86,63,0.14);
    }
    div[data-testid="stButton"] button:hover { background: var(--sandalwood); color: white; border: none; }
    textarea { border-radius: 12px !important; border-color: var(--border) !important; }
    @media (max-width: 700px) {
        .header-shell { align-items: flex-start; gap: 1rem; }
        .brand-title { font-size: 1.45rem; }
        .block-container { padding-left: 1rem; padding-right: 1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


if "generation_running" not in st.session_state:
    st.session_state.generation_running = False
if "generation_report" not in st.session_state:
    st.session_state.generation_report = None
if "generation_error" not in st.session_state:
    st.session_state.generation_error = None
if "generation_success" not in st.session_state:
    st.session_state.generation_success = None


header_status = "Ready"
header_class = ""
if st.session_state.generation_running:
    header_status = "Running"
    header_class = " status-running"
elif st.session_state.generation_success is True:
    header_status = "Completed"
    header_class = " status-completed"
elif st.session_state.generation_success is False:
    header_status = "Failed"
    header_class = " status-failed"

st.markdown(
    f"""
    <div class="header-shell">
        <div>
            <div class="brand-title">AGENTIC SOFTWARE FACTORY</div>
            <div class="brand-subtitle">From Requirements to Tested Software - Powered by Autonomous AI Agents.</div>
        </div>
        <div class="status-pill{header_class}">{header_status}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Build Your Software</div>', unsafe_allow_html=True)

description = st.text_area(
    "Project description",
    height=180,
    placeholder=(
        "Describe the software you want to build...\n\n"
        "Example: Build a Python Student Management System with SQLite database, "
        "CRUD operations, input validation, pytest unit tests, and documentation."
    ),
    label_visibility="collapsed",
)

generate_clicked = st.button(
    "Generate Project",
    disabled=st.session_state.generation_running,
    use_container_width=True,
)
st.markdown("</div>", unsafe_allow_html=True)

if generate_clicked:
    if not description or not description.strip():
        st.session_state.generation_error = "Please enter a software project description."
        st.session_state.generation_success = False
    elif not os.getenv("GEMINI_API_KEY"):
        st.session_state.generation_error = (
            "Gemini API key is missing. Add GEMINI_API_KEY to the project environment."
        )
        st.session_state.generation_success = False
    else:
        st.session_state.generation_running = True
        st.session_state.generation_error = None
        st.session_state.generation_success = None

        try:
            with st.spinner("Autonomous agents are developing and testing your project..."):
                try:
                    from orchestrator.workflow import SoftwareFactoryOrchestrator

                    orchestrator = SoftwareFactoryOrchestrator()
                    success = orchestrator.run_workflow(description.strip())
                except Exception as error:
                    success = False
                    st.session_state.generation_error = friendly_error(error)

            if success:
                st.session_state.generation_success = True
                st.session_state.generation_report = get_latest_report()
            else:
                st.session_state.generation_success = False
                st.session_state.generation_report = get_latest_report()
                if not st.session_state.generation_error:
                    st.session_state.generation_error = (
                        "The workflow did not complete successfully. "
                        "Review the latest execution report."
                    )
        finally:
            st.session_state.generation_running = False

        st.rerun()

if st.session_state.generation_error:
    st.error(st.session_state.generation_error)

report_data = st.session_state.generation_report or get_latest_report()

st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown('<div class="section-title">AI Agent Workflow</div>', unsafe_allow_html=True)

stage_statuses = {}
if report_data:
    for stage in report_data.get("stages", []):
        agent_name = STAGE_TO_AGENT.get(stage.get("name"))
        if agent_name:
            stage_statuses[agent_name] = stage.get("status", "Completed")

agent_columns = st.columns(3)
for index, agent in enumerate(AGENTS):
    column = agent_columns[index % 3]
    stage_status = stage_statuses.get(agent["name"])

    if st.session_state.generation_running:
        status = "Pending"
        status_class = ""
    elif stage_status:
        if "Failed" in stage_status:
            status = "Failed"
            status_class = " failed"
        elif "Completed" in stage_status:
            status = "Completed"
            status_class = " completed"
        else:
            status = stage_status
            status_class = ""
    elif report_data and agent["name"] == "Debugging Agent":
        status = "Skipped"
        status_class = " skipped"
    else:
        status = "Not run"
        status_class = ""

    with column:
        st.markdown(
            f"""
            <div class="agent-card">
                <strong>{agent["name"]}</strong>
                <div class="agent-responsibility">{agent["responsibility"]}</div>
                <div class="agent-status{status_class}">{status}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Execution Results</div>', unsafe_allow_html=True)

if report_data:
    metric_items = [
        ("Final status", report_data.get("final_status", "Unknown")),
        ("Project", report_data.get("project_name", "Unknown")),
        ("Total time", f"{report_data.get('total_duration_seconds', 0):.2f} s"),
        ("Generated files", report_data.get("files_generated", 0)),
        ("Tests executed", report_data.get("tests_executed", 0)),
        ("Tests passed", report_data.get("tests_passed", 0)),
        ("Tests failed", report_data.get("tests_failed", 0)),
        ("Test errors", report_data.get("test_errors", 0)),
        ("Debug attempts", report_data.get("debugging_attempts", 0)),
    ]
    result_columns = st.columns(3)
    for index, (label, value) in enumerate(metric_items):
        with result_columns[index % 3]:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
else:
    st.info("No execution report is available yet.")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Generated Files</div>', unsafe_allow_html=True)

project_directory, project_files = get_safe_project_files(report_data)
if project_directory and project_directory.exists():
    if project_files:
        with st.expander(f"{project_directory.name} ({len(project_files)} files)", expanded=False):
            for path in project_files:
                relative_path = path.relative_to(project_directory)
                extension = path.suffix.lower() or "No extension"
                st.markdown(f"`{relative_path.as_posix()}`  \n<span style='color:#806D63'>{extension}</span>", unsafe_allow_html=True)
    else:
        st.info("No safe generated files were found in the project directory.")
elif report_data:
    st.info("The generated project directory is missing.")
else:
    st.info("Generated files will appear after a workflow report is available.")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Execution Reports</div>', unsafe_allow_html=True)

markdown_path, json_path = get_report_paths(report_data)
if report_data and markdown_path and markdown_path.exists():
    st.caption(f"Latest report: {markdown_path.name}")
    try:
        markdown_text = markdown_path.read_text(encoding="utf-8")
        with st.expander("Read Markdown report", expanded=False):
            st.markdown(markdown_text)
        st.download_button(
            "Download Markdown Report",
            data=markdown_path.read_bytes(),
            file_name=markdown_path.name,
            mime="text/markdown",
            use_container_width=True,
        )
    except OSError:
        st.warning("The latest Markdown report could not be read.")

    if json_path and json_path.exists():
        st.download_button(
            "Download JSON Report",
            data=json_path.read_bytes(),
            file_name=json_path.name,
            mime="application/json",
            use_container_width=True,
        )
    else:
        st.info("The JSON report is missing.")
else:
    st.info("No execution report is available yet.")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    """
    <div class="footer">
        <strong>Agentic Software Factory</strong><br>
        Autonomous Multi-Agent Software Development System
    </div>
    """,
    unsafe_allow_html=True,
)
