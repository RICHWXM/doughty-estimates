import streamlit as st

st.set_page_config(page_title="Login – Doughty Estimates", layout="centered")

st.title("Doughty Estimates")
st.caption("R Doughty Construction Ltd")

st.markdown("---")

st.subheader("Login")
username = st.text_input("Username / Email")
password = st.text_input("Password", type="password")

if st.button("Log In", type="primary"):
    # Phase 1 placeholder – full authentication in next stage
    if username and password:
        st.session_state["logged_in"] = True
        st.session_state["user"] = username
        st.success(f"Welcome {username}")
        st.info("Full secure login will be activated when the app is hosted online.")
        st.switch_page("Home.py")
    else:
        st.warning("Enter username and password")

st.markdown("---")
st.caption("Multi-user support will be available later. You will be able to add extra users from Settings.")
st.caption("9 Goodwick Drive, Wrexham, LL13 0JY | 07894076066")
