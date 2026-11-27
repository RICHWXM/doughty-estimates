import streamlit as st
from pathlib import Path
import os
from datetime import datetime

st.set_page_config(page_title="Drawings – Doughty Estimates", layout="wide")

if "current_job" not in st.session_state or st.session_state.current_job is None:
    st.warning("No job selected. Open or create a job first.")
    st.stop()

job = st.session_state.current_job
job_id = job.get("id", "unknown")

UPLOAD_DIR = Path(__file__).parent.parent.parent / "data" / "uploads" / job_id
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

st.title("Drawings & Documents")
st.caption(f"{job.get('name', 'Current Job')}  •  Upload plans, structural drawings, specifications")

st.info("Upload all relevant PDFs here. They are stored with this job. Later you can use AI tools to read them, then paste or import the results into the Takeoff page for review.")

# ---------- UPLOAD ----------
st.subheader("Upload files")
uploaded_files = st.file_uploader(
    "Choose PDF files (plans, elevations, structural, specifications, Building Control, etc.)",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    for uploaded in uploaded_files:
        file_path = UPLOAD_DIR / uploaded.name
        with open(file_path, "wb") as f:
            f.write(uploaded.getbuffer())
        st.success(f"Saved: {uploaded.name}")

# ---------- LIST EXISTING ----------
st.subheader("Files for this job")
files = list(UPLOAD_DIR.glob("*.pdf"))
if files:
    for f in sorted(files):
        col1, col2, col3 = st.columns([4, 2, 1])
        col1.write(f"**{f.name}**")
        col2.write(f"{f.stat().st_size / 1024:.0f} KB")
        if col3.button("Remove", key=f"del_{f.name}"):
            f.unlink()
            st.rerun()
else:
    st.info("No drawings uploaded yet.")

# ---------- AI ASSIST NOTES ----------
st.markdown("---")
st.subheader("AI Assist / Notes from drawings")
st.caption("After running an external AI takeoff tool (or reviewing the drawings yourself), paste key results here. You can then transfer the numbers to the Takeoff page.")

if "ai_notes" not in job:
    job["ai_notes"] = ""

job["ai_notes"] = st.text_area(
    "Notes / AI results (rooms, sizes, roof areas, openings, special requirements, etc.)",
    value=job.get("ai_notes", ""),
    height=200,
    placeholder="Example:\nKitchen: 3200 × 2800 mm – solid floor\nDining: 4500 × 3700 mm – solid floor\nRoof area approx 65 m² – match existing tiles\nDormer windows: 2 × 1200 × 900\nRadon protection on solid floors..."
)

if st.button("Save Notes", type="primary"):
    st.session_state.current_job = job
    st.success("Notes saved with the job")

st.markdown("---")
st.write("**Next step:** Go to Takeoff and enter or adjust the measurements using the notes above.")

# Navigation
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("← Job Details"):
        st.switch_page("pages/1_Job_Details.py")
with c2:
    if st.button("Go to Takeoff →"):
        st.switch_page("pages/4_Takeoff.py")
with c3:
    if st.button("← Home"):
        st.switch_page("Home.py")
