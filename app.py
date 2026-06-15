import streamlit as st
import sys
import os
from dotenv import load_dotenv

load_dotenv()

sys.path.append("src")

from startup_lens.crew import build_crew

st.set_page_config(
    page_title="StartupLens",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 StartupLens")
st.subheader("AI-Powered Startup Analysis Platform")
st.sidebar.write(
    "SERPER Loaded:",
    bool(os.getenv("SERPER_API_KEY"))
)

idea = st.text_area(
    "Enter your startup idea:",
    height=150,
    placeholder="Example: AI tool for students to manage money and expenses"
)

if st.button("Analyze Startup"):

    with st.spinner("Analyzing startup..."):
        crew = build_crew()

        result = crew.kickoff(
            inputs={"idea": idea}
        )

    st.success("Analysis Complete!")
    st.markdown(result)