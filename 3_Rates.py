import streamlit as st
import json
from pathlib import Path

st.set_page_config(page_title="Rates – Doughty Estimates", layout="wide")

DATA_DIR = Path(__file__).parent.parent.parent / "data"
RATES_FILE = DATA_DIR / "rates.json"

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

def load_rates():
    if RATES_FILE.exists():
        with open(RATES_FILE) as f:
            return json.load(f)
    return DEFAULT_RATES.copy()

def save_rates(rates):
    with open(RATES_FILE, "w") as f:
        json.dump(rates, f, indent=2)

if "rates" not in st.session_state:
    st.session_state.rates = load_rates()

rates = st.session_state.rates

st.title("Labour & Trade Rates")
st.caption("These are your standard rates. You can still override them on individual jobs.")

st.subheader("Day Rates")
c1, c2 = st.columns(2)
with c1:
    rates["skilled_day"] = st.number_input("Skilled worker £/day", value=float(rates.get("skilled_day", 220)), step=5.0)
with c2:
    rates["labourer_day"] = st.number_input("Labourer £/day", value=float(rates.get("labourer_day", 150)), step=5.0)

st.subheader("Brickwork & Blockwork (labour only)")
c1, c2, c3 = st.columns(3)
with c1:
    rates["brick_laid"] = st.number_input("Brick laid £ each", value=float(rates.get("brick_laid", 1.15)), step=0.05, format="%.2f")
    rates["block_100"] = st.number_input("100mm block £ each", value=float(rates.get("block_100", 3.0)), step=0.10)
with c2:
    rates["block_140"] = st.number_input("140mm block £ each", value=float(rates.get("block_140", 3.5)), step=0.10)
    rates["trench_block"] = st.number_input("Trench block £ each", value=float(rates.get("trench_block", 4.5)), step=0.10)
with c3:
    rates["lintel_fit"] = st.number_input("Lintel fit £ each", value=float(rates.get("lintel_fit", 10.0)), step=1.0)

st.subheader("Plastering & Rendering")
c1, c2, c3 = st.columns(3)
with c1:
    rates["plastering_m2"] = st.number_input("Plastering £/m²", value=float(rates.get("plastering_m2", 40)), step=1.0)
with c2:
    rates["render_spray_m2"] = st.number_input("Spray render £/m²", value=float(rates.get("render_spray_m2", 60)), step=1.0)
with c3:
    rates["render_sand_m2"] = st.number_input("Sand & cement £/m²", value=float(rates.get("render_sand_m2", 40)), step=1.0)

st.subheader("Joinery")
rates["door_frame"] = st.number_input("Door + Frame (supply & fit) £", value=float(rates.get("door_frame", 200)), step=10.0)

st.info("Steelwork, trusses, groundworks, plumbing and electrics remain day-rate or per-job.")

if st.button("Save Rates", type="primary"):
    save_rates(rates)
    st.session_state.rates = rates
    st.success("Rates saved – they will be used on all new jobs")

if st.button("← Back to Home"):
    st.switch_page("Home.py")
