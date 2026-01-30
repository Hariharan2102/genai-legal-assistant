import streamlit as st
from utils.extractor import extract_text
from utils.clause_splitter import split_clauses
from utils.prompts import clause_explanation_prompt
from utils.risk_engine import get_clause_risk, get_contract_risk
from utils.llm import call_llm

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(page_title="GenAI Legal Assistant", layout="wide")

st.title("📄 GenAI Legal Assistant for SMEs")
st.write("Upload a contract to get plain-English explanations and risk insights.")

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------
uploaded_file = st.file_uploader(
    "Upload contract (PDF, DOCX, or TXT)",
    type=["pdf", "docx", "txt"]
)

analyze_btn = st.button("Analyze Contract")

# --------------------------------------------------
# SESSION STATE INIT
# --------------------------------------------------
if "contract_text" not in st.session_state:
    st.session_state.contract_text = ""

if "clauses" not in st.session_state:
    st.session_state.clauses = []

# --------------------------------------------------
# ANALYZE LOGIC
# --------------------------------------------------
if analyze_btn and uploaded_file:
    with st.spinner("Extracting contract text..."):
        contract_text = extract_text(uploaded_file)

    if not contract_text.strip():
        st.error("Could not extract text from this file.")
    else:
        st.session_state.contract_text = contract_text
        st.session_state.clauses = split_clauses(contract_text)
        st.success("Contract analyzed successfully!")

elif analyze_btn and not uploaded_file:
    st.warning("Please upload a contract file first.")

# --------------------------------------------------
# SHOW UPLOADED FILE
# --------------------------------------------------
if uploaded_file:
    st.info(f"Uploaded file: {uploaded_file.name}")

# --------------------------------------------------
# SHOW EXTRACTED TEXT
# --------------------------------------------------
if st.session_state.contract_text:
    st.subheader("📃 Extracted Contract Text")
    st.text_area(
        "Contract Text",
        st.session_state.contract_text,
        height=300
    )

# --------------------------------------------------
# RISK ANALYSIS + CLAUSE EXPLANATION
# --------------------------------------------------
if st.session_state.clauses:
    # Overall Contract Risk
    contract_risk = get_contract_risk(st.session_state.clauses)

    st.subheader("⚠️ Contract Risk Level")
    if contract_risk == "High":
        st.error("🔴 HIGH RISK CONTRACT")
    elif contract_risk == "Medium":
        st.warning("🟡 MEDIUM RISK CONTRACT")
    else:
        st.success("🟢 LOW RISK CONTRACT")

    st.subheader("🧠 Clause-by-Clause Explanation")

    for i, clause in enumerate(st.session_state.clauses[:5], start=1):
        clause_risk = get_clause_risk(clause)

        with st.expander(f"Clause {i} | Risk: {clause_risk}"):
            st.write("**Original Clause:**")
            st.write(clause)

            prompt = clause_explanation_prompt(clause)

            with st.spinner("Analyzing clause with GenAI..."):
                explanation = call_llm(prompt)

            st.markdown("**AI Explanation:**")
            st.markdown(explanation)
