import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Agentic AI Copilot",
    layout="centered"
)

st.title("🤖 Agentic AI Copilot")

st.write("End-to-end Agentic AI demo using LangGraph.")

goal = st.text_area(
    "Enter your goal",
    placeholder="Example: Analyze a dataset and generate insights"
)

if st.button("Run Agent"):
    if not goal.strip():
        st.warning("Please enter a goal.")
    else:
        try:
            response = requests.post(
                f"{BACKEND_URL}/run-agent",
                params={"goal": goal},
                timeout=120
            )

            if response.status_code == 200:
                data = response.json()

                st.subheader("🧠 Plan")
                st.text(data["plan"])

                st.subheader("⚙️ Execution Result")
                st.text(data["execution_result"])
            else:
                st.error("Backend returned an error.")
        except Exception as e:
            st.error(f"Failed to connect to backend: {e}")
