import streamlit as st
import json
from pathlib import Path

st.set_page_config(page_title="Jobs – Doughty Estimates", layout="wide")

DATA_DIR = Path(__file__).parent.parent.parent / "data"
JOBS_FILE = DATA_DIR / "jobs.json"

def load_jobs():
    if JOBS_FILE.exists():
        with open(JOBS_FILE) as f:
            return json.load(f)
    return []

st.title("All Jobs")
st.caption("R Doughty Construction Ltd")

jobs = load_jobs()
st.session_state.jobs = jobs

if not jobs:
    st.info("No jobs yet. Create one from the Home page.")
else:
    for job in reversed(jobs):
        with st.expander(f"{job.get('id', '')} – {job.get('name', 'Untitled')}  [{job.get('status', 'Active')}]"):
            st.write(f"**Client:** {job.get('client', '–')}")
            st.write(f"**Address:** {job.get('address', '–')}")
            st.write(f"**Type:** {job.get('job_type', '–')}")
            st.write(f"**Created:** {job.get('created', '–')}")
            if job.get("quote_total"):
                st.write(f"**Quote Total (inc VAT):** £{job.get('quote_total', 0):,.0f}")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Open Job", key=f"open_{job.get('id')}"):
                    st.session_state.current_job = job
                    st.switch_page("pages/1_Job_Details.py")
            with c2:
                if st.button("Go to Quote", key=f"quote_{job.get('id')}"):
                    st.session_state.current_job = job
                    st.switch_page("pages/5_Quote.py")

st.markdown("---")
if st.button("＋ New Job"):
    from datetime import date
    st.session_state.current_job = {
        "id": f"DE-{date.today().strftime('%Y%m%d')}-{len(jobs)+1:03d}",
        "name": "",
        "client": "",
        "client_email": "",
        "client_phone": "",
        "address": "",
        "job_type": "Extension",
        "notes": "",
        "status": "Active",
        "created": str(date.today()),
        "rooms": [],
        "openings": [],
        "plumber_price": 0.0,
        "plumber_ref": "",
        "electrician_price": 0.0,
        "electrician_ref": "",
        "materials_allowance": 0.0,
        "contingency_pct": 10.0,
        "payment_stages": [
            {"name": "Deposit", "pct": 20},
            {"name": "Stage 1", "pct": 25},
            {"name": "Stage 2", "pct": 25},
            {"name": "Stage 3", "pct": 20},
            {"name": "Final", "pct": 10},
        ],
    }
    st.switch_page("pages/1_Job_Details.py")

if st.button("← Home"):
    st.switch_page("Home.py")
