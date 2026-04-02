import streamlit as st
from datetime import date

st.set_page_config(page_title="💧 Water Tracker", page_icon="💧")

st.title("💧 Daily Water Tracker")
st.caption(f"Today: {date.today().strftime('%B %d, %Y')}")

# Initialize session state
if "total_ml" not in st.session_state:
    st.session_state.total_ml = 0
if "log" not in st.session_state:
    st.session_state.log = []

GOAL_ML = 2000

# Quick add buttons
st.subheader("Quick add")
col1, col2, col3, col4 = st.columns(4)
amounts = {"Small cup\n150ml": 150, "Glass\n250ml": 250, "Bottle\n500ml": 500, "Large\n1000ml": 1000}

for col, (label, ml) in zip([col1, col2, col3, col4], amounts.items()):
    if col.button(label, use_container_width=True):
        st.session_state.total_ml += ml
        st.session_state.log.append(f"+{ml}ml")

# Custom amount
st.subheader("Custom amount")
custom = st.number_input("Enter ml", min_value=1, max_value=5000, value=200, step=50)
if st.button("Add custom amount", type="primary"):
    st.session_state.total_ml += custom
    st.session_state.log.append(f"+{custom}ml (custom)")

st.divider()

# Progress
total = st.session_state.total_ml
progress = min(total / GOAL_ML, 1.0)

st.subheader("Today's progress")
st.progress(progress)

if total >= GOAL_ML:
    st.success(f"🎉 Goal reached! {total}ml / {GOAL_ML}ml")
elif total >= GOAL_ML * 0.5:
    st.info(f"💧 Halfway there! {total}ml / {GOAL_ML}ml")
else:
    st.warning(f"🥤 Keep drinking! {total}ml / {GOAL_ML}ml")

# Log
if st.session_state.log:
    st.subheader("Log")
    for entry in reversed(st.session_state.log):
        st.text(entry)

# Reset
st.divider()
if st.button("Reset for new day"):
    st.session_state.total_ml = 0
    st.session_state.log = []
    st.rerun()
