import streamlit as st
from medications import medications

st.title("Dosewise")

st.header("YOUR MEDICATION DASHBOARD")

st.subheader("Today's medication schedule")

for med in medications:
    col1, col2 = st.columns([1,1])
    col1.write(f"**{med['time']}**")
    col1.write(f"**{med['name']}**")
    if {med['completed']} == 'Completed': 
        col2.write(f"**Completed**")
    else:
        col2.write(f"**Upcoming**")
    st.divider()