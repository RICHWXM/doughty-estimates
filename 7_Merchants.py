import streamlit as st
import json
from pathlib import Path

st.set_page_config(page_title="Merchants – Doughty Estimates", layout="wide")

DATA_DIR = Path(__file__).parent.parent.parent / "data"
MERCHANTS_FILE = DATA_DIR / "merchants.json"

DEFAULT_MERCHANTS = [
    {"company": "Watkin & Williams", "contact": "", "email": "", "phone": "", "notes": "Llangollen – local"},
    {"company": "Huws Gray", "contact": "", "email": "", "phone": "", "notes": "Wrexham"},
    {"company": "Jewson", "contact": "", "email": "", "phone": "", "notes": "Wrexham / Denbigh"},
    {"company": "Travis Perkins", "contact": "", "email": "", "phone": "", "notes": "Wrexham / Denbigh"},
    {"company": "MKM", "contact": "", "email": "", "phone": "", "notes": "Ruthin"},
]

def load_merchants():
    if MERCHANTS_FILE.exists():
        with open(MERCHANTS_FILE) as f:
            return json.load(f)
    return DEFAULT_MERCHANTS.copy()

def save_merchants(data):
    with open(MERCHANTS_FILE, "w") as f:
        json.dump(data, f, indent=2)

if "merchants" not in st.session_state:
    st.session_state.merchants = load_merchants()

st.title("Merchant Contacts")
st.caption("Add the merchants you send material lists to. You can add more at any time.")

merchants = st.session_state.merchants

for i, m in enumerate(merchants):
    with st.expander(f"{m.get('company', 'Merchant')} – {m.get('contact') or 'No contact name'}"):
        m["company"] = st.text_input("Company", m.get("company", ""), key=f"co{i}")
        m["contact"] = st.text_input("Contact Name", m.get("contact", ""), key=f"cn{i}")
        m["email"] = st.text_input("Email", m.get("email", ""), key=f"em{i}")
        m["phone"] = st.text_input("Phone", m.get("phone", ""), key=f"ph{i}")
        m["notes"] = st.text_input("Notes", m.get("notes", ""), key=f"no{i}")

st.markdown("---")
st.subheader("Add New Merchant")
new_co = st.text_input("Company name", key="new_co")
new_contact = st.text_input("Contact name", key="new_contact")
new_email = st.text_input("Email", key="new_email")
new_phone = st.text_input("Phone", key="new_phone")
new_notes = st.text_input("Notes", key="new_notes")

if st.button("Add Merchant"):
    if new_co:
        merchants.append({
            "company": new_co,
            "contact": new_contact,
            "email": new_email,
            "phone": new_phone,
            "notes": new_notes,
        })
        st.session_state.merchants = merchants
        save_merchants(merchants)
        st.success(f"Added {new_co}")
        st.rerun()
    else:
        st.warning("Enter a company name")

if st.button("Save All Changes", type="primary"):
    save_merchants(merchants)
    st.session_state.merchants = merchants
    st.success("Merchants saved")

st.markdown("---")
if st.button("← Home"):
    st.switch_page("Home.py")
