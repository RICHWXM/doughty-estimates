import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Takeoff – Doughty Estimates", layout="wide")

if "current_job" not in st.session_state or st.session_state.current_job is None:
    st.warning("No job selected. Go to Home and open or create a job.")
    st.stop()

job = st.session_state.current_job
job.setdefault("rooms", [])
job.setdefault("openings", [])

st.title("Takeoff")
st.caption(f"{job.get('name', 'Current Job')}  •  Measurements in millimetres")

# ---------- ROOMS ----------
st.subheader("Rooms & Areas")

with st.expander("Add a room", expanded=not job["rooms"]):
    c1, c2, c3, c4 = st.columns([2, 1, 1, 1])
    with c1:
        r_name = st.text_input("Room name", placeholder="e.g. Kitchen")
    with c2:
        r_len = st.number_input("Length (mm)", min_value=0, step=50, value=0)
    with c3:
        r_wid = st.number_input("Width (mm)", min_value=0, step=50, value=0)
    with c4:
        r_ht = st.number_input("Height (mm)", min_value=0, value=2400, step=50)

    c5, c6 = st.columns([1, 3])
    with c5:
        r_solid = st.checkbox("Solid floor")
    with c6:
        r_note = st.text_input("Notes", placeholder="SOLID – prepare for Wunda / SUSPENDED – do not break out")

    if st.button("Add Room", type="primary"):
        if r_name and r_len > 0 and r_wid > 0:
            floor = round((r_len / 1000) * (r_wid / 1000), 2)
            wall = round(2 * ((r_len / 1000) + (r_wid / 1000)) * (r_ht / 1000), 2)
            job["rooms"].append({
                "name": r_name,
                "length_mm": r_len,
                "width_mm": r_wid,
                "height_mm": r_ht,
                "floor_m2": floor,
                "wall_m2": wall,
                "ceiling_m2": floor,
                "solid": r_solid,
                "note": r_note,
            })
            st.session_state.current_job = job
            st.success(f"Added {r_name} – {floor} m² floor")
            st.rerun()
        else:
            st.warning("Please enter a name, length and width.")

if job["rooms"]:
    # Display with delete option
    for i, room in enumerate(job["rooms"]):
        cols = st.columns([3, 1.5, 1.5, 1.5, 1.5, 1])
        cols[0].write(f"**{room['name']}**")
        cols[1].write(f"{room['length_mm']} × {room['width_mm']} mm")
        cols[2].metric("Floor", f"{room['floor_m2']:.2f} m²")
        cols[3].metric("Wall", f"{room['wall_m2']:.2f} m²")
        cols[4].write("Solid" if room.get("solid") else "")
        if cols[5].button("Remove", key=f"del_room_{i}"):
            job["rooms"].pop(i)
            st.session_state.current_job = job
            st.rerun()

    total_floor = sum(r["floor_m2"] for r in job["rooms"])
    solid_floor = sum(r["floor_m2"] for r in job["rooms"] if r.get("solid"))
    total_wall = sum(r["wall_m2"] for r in job["rooms"])

    m1, m2, m3 = st.columns(3)
    m1.metric("Total Floor Area", f"{total_floor:.1f} m²")
    m2.metric("Solid Floor Area", f"{solid_floor:.1f} m²")
    m3.metric("Gross Wall Area", f"{total_wall:.1f} m²")
else:
    st.info("No rooms added yet.")

st.markdown("---")

# ---------- OPENINGS ----------
st.subheader("Doors, Windows & Roof Lights")

with st.expander("Add an opening", expanded=not job["openings"]):
    c1, c2, c3, c4, c5 = st.columns([1.5, 2, 1, 1, 1])
    with c1:
        o_type = st.selectbox("Type", ["Door", "Window", "Roof Light", "Dormer Window", "Other"])
    with c2:
        o_loc = st.text_input("Location", placeholder="e.g. Kitchen")
    with c3:
        o_w = st.number_input("Width (mm)", min_value=0, step=10, value=0)
    with c4:
        o_h = st.number_input("Height (mm)", min_value=0, step=10, value=0)
    with c5:
        o_qty = st.number_input("Qty", min_value=1, value=1)

    o_notes = st.text_input("Specification / notes", placeholder="Match existing / as drawing")

    if st.button("Add Opening", type="primary"):
        if o_w > 0 and o_h > 0:
            area = round((o_w / 1000) * (o_h / 1000) * o_qty, 3)
            job["openings"].append({
                "type": o_type,
                "location": o_loc,
                "width_mm": o_w,
                "height_mm": o_h,
                "qty": o_qty,
                "area_m2": area,
                "notes": o_notes,
            })
            st.session_state.current_job = job
            st.success(f"Added {o_qty} × {o_type}")
            st.rerun()
        else:
            st.warning("Please enter width and height.")

if job["openings"]:
    for i, op in enumerate(job["openings"]):
        cols = st.columns([2, 2, 2, 1, 1, 1])
        cols[0].write(f"**{op['type']}**")
        cols[1].write(op.get("location", ""))
        cols[2].write(f"{op['width_mm']} × {op['height_mm']} mm")
        cols[3].write(f"Qty: {op['qty']}")
        cols[4].write(f"{op['area_m2']:.2f} m²")
        if cols[5].button("Remove", key=f"del_op_{i}"):
            job["openings"].pop(i)
            st.session_state.current_job = job
            st.rerun()

    total_open_area = sum(o["area_m2"] for o in job["openings"])
    st.metric("Total Opening Area", f"{total_open_area:.2f} m²")
else:
    st.info("No openings added yet.")

st.markdown("---")
st.info("**Future AI assistance:** This section is designed so drawing-reading tools can later suggest rooms, sizes and openings automatically. You will always be able to review and edit the results.")

# Navigation
st.markdown("---")
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("← Job Details"):
        st.switch_page("pages/1_Job_Details.py")
with c2:
    if st.button("Save Takeoff", type="primary"):
        st.session_state.current_job = job
        st.success("Takeoff saved")
with c3:
    if st.button("Go to Quote →"):
        st.switch_page("pages/5_Quote.py")
