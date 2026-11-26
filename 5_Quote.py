import streamlit as st
import json
from pathlib import Path
from datetime import date

st.set_page_config(page_title="Quote – Doughty Estimates", layout="wide")

COMPANY = {
    "name": "R Doughty Construction Ltd",
    "address": "9 Goodwick Drive, Wrexham, LL13 0JY",
    "phone": "07894076066",
    "email": "info@rdoughtyconstruction.co.uk",
    "web": "rdoughtyconstruction.co.uk",
    "company_no": "15404956",
    "vat_no": "472159385",
}

if "current_job" not in st.session_state or st.session_state.current_job is None:
    st.warning("No job selected.")
    st.stop()

job = st.session_state.current_job
rates = st.session_state.get("rates", {})

st.title("Create Quote")
st.caption(job.get("name", "Current Job"))

# ---------- CALCULATIONS ----------
rooms = job.get("rooms", [])
openings = job.get("openings", [])
total_wall = sum(r.get("wall_m2", 0) for r in rooms)
total_floor = sum(r.get("floor_m2", 0) for r in rooms)
num_doors = sum(o.get("qty", 0) for o in openings if o.get("type") == "Door") or 10

plaster_cost = total_wall * rates.get("plastering_m2", 40)
door_cost = num_doors * rates.get("door_frame", 200)

st.subheader("1. Day-rate estimates")
c1, c2, c3 = st.columns(3)
with c1:
    days_ground_s = st.number_input("Groundworks skilled days", min_value=0, value=6)
    days_ground_l = st.number_input("Groundworks labour days", min_value=0, value=4)
with c2:
    days_roof_s = st.number_input("Roof + dormer skilled days", min_value=0, value=10)
    days_roof_l = st.number_input("Roof labour days", min_value=0, value=5)
with c3:
    days_steel = st.number_input("Steelwork skilled days", min_value=0, value=4)
    days_other = st.number_input("Prelims / other skilled days", min_value=0, value=6)

ground = days_ground_s * rates.get("skilled_day", 220) + days_ground_l * rates.get("labourer_day", 150)
roof = days_roof_s * rates.get("skilled_day", 220) + days_roof_l * rates.get("labourer_day", 150)
steel = days_steel * rates.get("skilled_day", 220)
other = days_other * rates.get("skilled_day", 220)

st.subheader("2. Brick & Block (approx)")
c1, c2, c3 = st.columns(3)
with c1:
    est_bricks = st.number_input("Bricks to lay", min_value=0, value=2000)
with c2:
    est_b100 = st.number_input("100mm blocks", min_value=0, value=350)
with c3:
    est_b140 = st.number_input("140mm blocks", min_value=0, value=120)

brick_cost = est_bricks * rates.get("brick_laid", 1.15)
block_cost = est_b100 * rates.get("block_100", 3) + est_b140 * rates.get("block_140", 3.5)

labour_total = plaster_cost + door_cost + ground + roof + steel + other + brick_cost + block_cost

st.subheader("3. Materials, Plumbing & Electrical")
c1, c2, c3 = st.columns(3)
with c1:
    materials = st.number_input("Materials allowance £ (from merchants)", min_value=0.0, value=float(job.get("materials_allowance", 16000)), step=500.0)
with c2:
    plumber = st.number_input("Plumber’s quote £ (net)", min_value=0.0, value=float(job.get("plumber_price", 0)), step=100.0)
    plumber_ref = st.text_input("Plumber reference / notes", job.get("plumber_ref", ""))
with c3:
    electrician = st.number_input("Electrician’s quote £ (net)", min_value=0.0, value=float(job.get("electrician_price", 0)), step=100.0)
    electrician_ref = st.text_input("Electrician reference / notes", job.get("electrician_ref", ""))

cont_pct = st.slider("Contingency %", 0, 20, int(job.get("contingency_pct", 10)))

# Totals
construction_net = labour_total + materials
subtotal_net = construction_net + plumber + electrician
contingency = subtotal_net * (cont_pct / 100)
net_total = subtotal_net + contingency
vat = net_total * 0.20
grand_total = net_total + vat

st.markdown("---")
st.subheader("4. Payment Plan (enter percentages)")
st.caption("Percentages must add up to 100%. The app calculates the £ amounts + VAT automatically.")

if "payment_stages" not in job:
    job["payment_stages"] = [
        {"name": "Deposit", "pct": 20},
        {"name": "Stage 1", "pct": 25},
        {"name": "Stage 2", "pct": 25},
        {"name": "Stage 3", "pct": 20},
        {"name": "Final", "pct": 10},
    ]

stages = job["payment_stages"]
total_pct = 0
stage_rows = []
for i, stage in enumerate(stages):
    c1, c2 = st.columns([3, 1])
    with c1:
        stage["name"] = st.text_input(f"Stage {i+1} name", stage.get("name", ""), key=f"sn{i}")
    with c2:
        stage["pct"] = st.number_input(f"%", min_value=0, max_value=100, value=int(stage.get("pct", 0)), key=f"sp{i}")
    total_pct += stage["pct"]
    stage_rows.append(stage)

st.write(f"**Total percentage: {total_pct}%** {'✅' if total_pct == 100 else '⚠️ Must equal 100%'}")

# ---------- SUMMARY ----------
st.markdown("---")
st.subheader("Quote Summary")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Labour", f"£{labour_total:,.0f}")
col2.metric("Materials", f"£{materials:,.0f}")
col3.metric("Plumbing", f"£{plumber:,.0f}")
col4.metric("Electrical", f"£{electrician:,.0f}")

col1, col2, col3 = st.columns(3)
col1.metric("Net Total", f"£{net_total:,.0f}")
col2.metric("VAT 20%", f"£{vat:,.0f}")
col3.metric("Grand Total (inc VAT)", f"£{grand_total:,.0f}")

# Payment plan table
if total_pct == 100:
    st.markdown("#### Payment Plan (calculated)")
    import pandas as pd
    plan_data = []
    for s in stage_rows:
        net_amt = net_total * (s["pct"] / 100)
        vat_amt = net_amt * 0.20
        inc_amt = net_amt + vat_amt
        plan_data.append({
            "Stage": s["name"],
            "%": s["pct"],
            "Net £": round(net_amt, 2),
            "VAT £": round(vat_amt, 2),
            "Total inc VAT £": round(inc_amt, 2),
        })
    st.dataframe(pd.DataFrame(plan_data), use_container_width=True)

# Save back to job
job["materials_allowance"] = materials
job["plumber_price"] = plumber
job["plumber_ref"] = plumber_ref
job["electrician_price"] = electrician
job["electrician_ref"] = electrician_ref
job["contingency_pct"] = cont_pct
job["payment_stages"] = stage_rows
job["quote_net"] = net_total
job["quote_vat"] = vat
job["quote_total"] = grand_total
st.session_state.current_job = job

st.markdown("---")
st.success("This is the core of the quote engine. The professional PDF with logo and Accept/Decline will be added in the next build step.")

c1, c2 = st.columns(2)
with c1:
    if st.button("← Back to Takeoff"):
        st.switch_page("pages/4_Takeoff.py")
with c2:
    if st.button("Save Quote Data", type="primary"):
        st.success("Quote figures saved to job")
