import streamlit as st
import pandas as pd

st.set_page_config(page_title="Materials – Doughty Estimates", layout="wide")

if "current_job" not in st.session_state or st.session_state.current_job is None:
    st.warning("No job selected. Open a job first.")
    st.stop()

job = st.session_state.current_job
rooms = job.get("rooms", [])
openings = job.get("openings", [])

st.title("Material List")
st.caption(f"{job.get('name', 'Current Job')}  •  Quantities are approximate – confirm on site")

total_wall = sum(r.get("wall_m2", 0) for r in rooms)
solid_floor = sum(r.get("floor_m2", 0) for r in rooms if r.get("solid"))
num_doors = sum(o.get("qty", 0) for o in openings if o.get("type") == "Door") or 8
num_windows = sum(o.get("qty", 0) for o in openings if "Window" in o.get("type", "") or "Roof" in o.get("type", "")) or 12

materials = [
    ["Facing bricks – match existing", "1,000", "3–5", "Exact match – sample needed"],
    ["Dense blocks 100mm", "each", "300–500", ""],
    ["Dense blocks 140mm", "each", "100–200", ""],
    ["Cavity insulation", "m²", str(round(total_wall * 0.5)) if total_wall else "–", ""],
    ["Wall ties", "each", "250–400", ""],
    ["DPC / cavity trays / radon", "m", "40–60", ""],
    ["Radon sump kit", "set", "1" if solid_floor > 0 else "0", "Solid floors only"],
    ["A193 mesh", "m²", str(round(solid_floor * 1.2)) if solid_floor else "0", ""],
    ["DPM / radon membrane", "m²", str(round(solid_floor * 1.3)) if solid_floor else "0", "Kitchen & Dining"],
    ["Roof tiles/slates – match existing", "m²", "60–80", "Exact match"],
    ["Underlay + battens", "lot", "1", ""],
    ["uPVC fascia – match colour", "m", "25–35", "Colour critical"],
    ["uPVC soffit – match colour", "m", "25–35", ""],
    ["Guttering + downpipes + clips", "m", "30–40", "Match existing"],
    ["12.5mm plasterboard", "sheet", str(max(40, round(total_wall / 2.5))) if total_wall else "–", ""],
    ["Moisture-resistant board", "sheet", "15–30", "Wet rooms"],
    ["Internal doors + frames", "each", str(num_doors), ""],
    ["Windows (supply)", "each", str(num_windows), "As schedule"],
    ["External door", "each", "1", ""],
    ["Lintels", "each", "8–15", "As structural"],
    ["Steel beams", "lot", "1", "As structural drawings"],
]

df = pd.DataFrame(materials, columns=["Item", "Unit", "Qty (approx)", "Notes"])

st.dataframe(df, use_container_width=True, hide_index=True)

col1, col2 = st.columns(2)
with col1:
    st.download_button(
        "Download Material List (CSV)",
        df.to_csv(index=False),
        file_name=f"Materials_{job.get('id', 'job')}.csv",
        mime="text/csv",
        use_container_width=True
    )
with col2:
    st.download_button(
        "Download Material List (Excel-ready)",
        df.to_csv(index=False, sep="\t"),
        file_name=f"Materials_{job.get('id', 'job')}.tsv",
        mime="text/tab-separated-values",
        use_container_width=True
    )

st.info("Always request samples for bricks, tiles, fascia and soffit colours. Quantities will be refined after site measure and merchant feedback.")

st.markdown("---")
st.subheader("Next steps")
st.write("1. Download the list and send it to your merchants.")
st.write("2. Enter the prices you receive back on the Quote page.")
st.write("3. The quote will then use the material figures in the final total.")

st.markdown("---")
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("← Back to Takeoff"):
        st.switch_page("pages/4_Takeoff.py")
with c2:
    if st.button("Go to Quote →"):
        st.switch_page("pages/5_Quote.py")
with c3:
    if st.button("View Merchants"):
        st.switch_page("pages/7_Merchants.py")
