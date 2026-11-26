"""
Doughty Estimates – Phase 1
R Doughty Construction Ltd
"""

import streamlit as st
import json
import os
from datetime import date
from pathlib import Path

# --------------------------------------------------
# CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Doughty Estimates",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)
JOBS_FILE = DATA_DIR / "jobs.json"
RATES_FILE = DATA_DIR / "rates.json"

# --------------------------------------------------
# DEFAULT RATES
# --------------------------------------------------
DEFAULT_RATES = {
    "skilled_day": 220.0,
    "labourer_day": 150.0,
    "brick_laid": 1.15,
    "block_100": 3.00,
    "block_140": 3.50,
    "trench_block": 4.50,
    "lintel_fit": 10.00,
    "plastering_m2": 40.0,
    "render_spray_m2": 60.0,
    "render_sand_m2": 40.0,
    "door_frame": 200.0,
}

COMPANY = {
    "name": "R Doughty Construction Ltd",
    "address": "9 Goodwick Drive, Wrexham, LL13 0JY",
    "phone": "07894076066",
    "email": "info@rdoughtyconstruction.co.uk",
    "web": "rdoughtyconstruction.co.uk",
    "company_no": "15404956",
    "vat_no": "472159385",
}

# --------------------------------------------------
# HELPERS
# --------------------------------------------------
def load_json(path, default):
    if path.exists():
        try:
            with open(path, "r") as f:
                return json.load(f)
        except:
            return default
    return default

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)

def load_rates():
    return load_json(RATES_FILE, DEFAULT_RATES.copy())

def save_rates(rates):
    save_json(RATES_FILE, rates)

def load_jobs():
    return load_json(JOBS_FILE, [])

def save_jobs(jobs):
    save_json(JOBS_FILE, jobs)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "rates" not in st.session_state:
    st.session_state.rates = load_rates()

if "jobs" not in st.session_state:
    st.session_state.jobs = load_jobs()

if "current_job" not in st.session_state:
    st.session_state.current_job = None

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
with st.sidebar:
    st.title("Doughty Estimates")
    st.caption(COMPANY["name"])
    st.markdown("---")
    st.markdown(f"**{COMPANY['phone']}**")
    st.markdown(f"{COMPANY['email']}")
    st.markdown("---")
    st.info("Phase 1 – Core system")

# --------------------------------------------------
# HOME
# --------------------------------------------------
st.title("Doughty Estimates")
st.markdown(f"**{COMPANY['name']}** · {COMPANY['address']}")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Active Jobs", len([j for j in st.session_state.jobs if j.get("status") == "Active"]))
with col2:
    st.metric("Total Jobs", len(st.session_state.jobs))
with col3:
    st.metric("Rates Loaded", "Yes")

st.markdown("---")
st.subheader("Quick Actions")

c1, c2, c3, c4 = st.columns(4)
with c1:
    if st.button("＋ New Job", use_container_width=True):
        st.session_state.current_job = {
            "id": f"DE-{date.today().strftime('%Y%m%d')}-{len(st.session_state.jobs)+1:03d}",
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

with c2:
    if st.button("View All Jobs", use_container_width=True):
        st.switch_page("pages/2_Jobs_List.py")

with c3:
    if st.button("Edit Rates", use_container_width=True):
        st.switch_page("pages/3_Rates.py")

with c4:
    if st.button("Merchants", use_container_width=True):
        st.switch_page("pages/7_Merchants.py")

c5, c6 = st.columns(2)
with c5:
    if st.button("Upload Drawings", use_container_width=True):
        st.switch_page("pages/9_Drawings.py")
with c6:
    if st.button("Takeoff", use_container_width=True):
        st.switch_page("pages/4_Takeoff.py")

st.markdown("---")
st.subheader("Workflow")
st.write("Typical order for a new job:")
st.write("1. Create Job → 2. Takeoff (Rooms & Openings) → 3. Materials list → 4. Quote (enter rates & payment plan) → 5. Download PDF")

st.markdown("---")
st.subheader("Recent Jobs")
if st.session_state.jobs:
    for job in reversed(st.session_state.jobs[-5:]):
        st.write(f"**{job.get('id')}** – {job.get('name', 'Untitled')} ({job.get('status', 'Active')})")
else:
    st.info("No jobs yet. Click **New Job** to start.")

st.markdown("---")
st.caption(f"{COMPANY['name']} | Company No: {COMPANY['company_no']} | VAT: {COMPANY['vat_no']}")
st.caption(f"{COMPANY['web']} | {COMPANY['phone']} | {COMPANY['email']}")
