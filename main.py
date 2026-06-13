import streamlit as st
from pathlib import Path
from file_reader import read_report_file
from core_engine import run_agent

st.set_page_config(
    page_title="Medical Report Simplifier",
    page_icon="🩺",
    layout="wide"
)

st.title("AI Medical Report Decoder")

uploaded_file = st.file_uploader(
    "Upload Medical Report",
    type=["pdf", "txt"]
)
LANGUAGES = [
    "English", "Hindi", "Tamil", "Telugu", "Bengali",
    "Marathi", "Gujarati", "Kannada", "Malayalam", "Punjabi",
    "Urdu", "Arabic", "French", "Spanish", "German","Portuguese","Chinese","Japanese","Korean","Tagalog"
]
language = st.selectbox(
    "Explanation Language",
    options=LANGUAGES,
    index=0,
    help="Choose the language for AI-generated explanations"
)

if uploaded_file:

    suffix = Path(uploaded_file.name).suffix
    temp_path = Path(f"temp_report{suffix}")


    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("Report uploaded successfully")

    if st.button("Analyze Report"):

        with st.spinner("Reading report..."):

            raw_text = read_report_file(str(temp_path))

        state = {
            "raw_str": raw_text,
            "extracted_str": [],
            "analyzed_tests": [],
            "explanations": [],
            "current_step": "start",
            "done": False,
            "language": language
        }

        with st.spinner("Running AI Agent..."):

            final_state = run_agent(state)

        st.success("Analysis Complete")

        st.subheader("Analysis")

        if not final_state["analyzed_tests"]:
            st.warning(
                "No test values could be extracted from this report. "
                "Please ensure the report contains lines in the format: "
                "`Test Name   VALUE   UNIT   LOW-HIGH`"
            )
        else:
            for test in final_state["analyzed_tests"]:
                st.write(
                    f"**{test['test_name']}** "
                    f"({test['value']} {test['unit']}) "
                    f"→ {test['status'].upper()}"
                )


        st.subheader("Medical Explanations")

        for item in final_state["explanations"]:

            with st.expander(item["test_name"]):

                st.write(item["explanation"])

