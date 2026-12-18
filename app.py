import streamlit as st
from medications import medications

st.title("Dosewise")

st.header("YOUR MEDICATION DASHBOARD")

st.subheader("Today's medication schedule")

for med in medications:
    col1, col2, col3 = st.columns([1,1,3])
    col1.write(f"**{med['time']}**")
    col1.write(f"**{med['name']}**")
    col3.write(f"**{med['completed']}**")
    st.divider()