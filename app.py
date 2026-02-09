import streamlit as st
from graph import build_graph
from state import IncidentState

st.set_page_config(page_title="AI Incident Commander", layout="centered")
st.title("🚨 AI Incident Commander")

signal = st.text_input(
    "Incoming Signal",
    "Spike in payment failures detected"
)

if st.button("Analyze Incident"):
    app = build_graph()
    state = IncidentState(raw_signal=signal)
    result = app.invoke(state)

    st.subheader("Decision")
    st.write(result["decision"])

    st.subheader("Confidence")
    st.progress(result["confidence"])

    if result["disagreement"]:
        st.warning("LLM and legacy rules disagreed")

    st.subheader("Explanation")
    st.write(result["explanation"])
