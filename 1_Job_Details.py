import streamlit as st
from datetime import date
import json
from pathlib import Path

st.set_page_config(page_title="Job Details – Doughty Estimates", layout="wide")

DATA_DIR = Path(__file__).parent.parent.parent / "data"
JOBS_FILE = DATA_DIR / "jobs.json"

def load_jobs():
    if JOBS_FILE.exists():
        with open(JOBS_FILE) as f:
            return json.load(f)
    return []

def save_jobs(jobs):
    with open(JOBS_FILE, "w") as f:
        json.dump(jobs, f, indent=2, default=str)

if "current_job" not in st.session_state or st.session_state.current_job is None:
    st.warning("No job selected. Go to Home and create a New Job.")
    st.stop()

job = st.session_state.current_job

st.title("Job Details")
st.caption(f"Job ID: {job.get('id', 'New')}")

col1, col2 = st.columns(2)

with col1:
    job["name"] = st.text_input("Job / Project Name", job.get("name", ""))
    job["client"] = st.text_input("Client Name", job.get("client", ""))
    job["client_email"] = st.text_input("Client Email", job.get("client_email", ""))
    job["client_phone"] = st.text_input("Client Phone", job.get("client_phone", ""))

with col2:
    job["address"] = st.text_area("Site Address", job.get("address", ""), height=100)
    job["job_type"] = st.selectbox(
        "Job Type",
        ["Extension", "New Build", "Renovation", "Conversion", "Other"],
        index=["Extension", "New Build", "Renovation", "Conversion", "Other"].index(job.get("job_type", "Extension"))
    )
    job["status"] = st.selectbox("Status", ["Active", "Quoted", "Accepted", "Won", "Lost", "Archived"],
                                  index=["Active", "Quoted", "Accepted", "Won", "Lost", "Archived"].index(job.get("status", "Active")))

job["notes"] = st.text_area("Special Notes / Client Changes", job.get("notes", ""), height=120,
                            placeholder="e.g. Bathroom into airing cupboard only, solid floors in Kitchen & Dining, ASHP cancelled...")

st.markdown("---")
st.subheader("Quick Load Example")
if st.button("Load South Col details"):
    job["name"] = "South Col – Extensions, Alterations & Dormer"
    job["client"] = "Homeowner"
    job["address"] = "South Col, Maesmawr Road, Llangollen, Denbighshire, LL20 7PG"
    job["job_type"] = "Extension"
    job["notes"] = ("Bathroom into airing cupboard/shower only (not landing). "
                    "Solid floors only in Kitchen & Dining – prepare for Wunda UFH by others. "
                    "ASHP cancelled. Construction elements only. Radon on solid floors. Match existing materials.")
    st.success("South Col details loaded")
    st.rerun()

st.markdown("---")
c1, c2, c3, c4 = st.columns(4)
with c1:
    if st.button("Save Job", type="primary", use_container_width=True):
        jobs = load_jobs()
        # Update or append
        found = False
        for i, j in enumerate(jobs):
            if j.get("id") == job.get("id"):
                jobs[i] = job
                found = True
                break
        if not found:
            jobs.append(job)
        save_jobs(jobs)
        st.session_state.jobs = jobs
        st.session_state.current_job = job
        st.success("Job saved")
with c2:
    if st.button("Upload Drawings", use_container_width=True):
        st.switch_page("pages/9_Drawings.py")
with c3:
    if st.button("Go to Takeoff →", use_container_width=True):
        st.switch_page("pages/4_Takeoff.py")
with c4:
    if st.button("← Back to Home", use_container_width=True):
        st.switch_page("Home.py")
