import streamlit as st
from main import get_data_from_database

st.set_page_config(
    page_title="NL2SQL Engine",
    page_icon="🤖📊",
    layout="centered"
)

# ---------- MINIMAL STYLE ----------
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 700px;
    }

    h1 {
        font-size: 28px !important;
        font-weight: 600 !important;
        text-align: center;
        margin-bottom: 0.2rem;
    }

    .subtext {
        text-align: center;
        color: #6b7280;
        margin-bottom: 2rem;
    }

    textarea {
        border-radius: 10px !important;
        border: 1px solid #e5e7eb !important;
        font-size: 15px !important;
    }

    button[kind="primary"] {
        width: 100%;
        border-radius: 10px;
        height: 45px;
        font-size: 16px;
        font-weight: 500;
    }

    .stFileUploader {
        border: 1px dashed #d1d5db;
        padding: 10px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("<h1>NL2SQL Engine</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtext'>Ask questions about your data</div>", unsafe_allow_html=True)

# ---------- FILE UPLOAD ----------
uploaded_file = st.file_uploader("Upload database", type=["db", "sqlite", "sqlite3"])

# ---------- QUERY INPUT ----------
user_query = st.text_area(
    "Your question",
    placeholder="e.g. Total products sold in 2025",
    label_visibility="collapsed"
)

# ---------- BUTTON ----------
if st.button("Analyze", use_container_width=True):

    if uploaded_file is None:
        st.warning("Upload a database first.")
    
    elif user_query.strip() == "":
        st.warning("Enter a question.")
    
    else:
        with open("temp.db", "wb") as f:
            f.write(uploaded_file.read())

        with st.spinner("Analyzing..."):
            database_response = get_data_from_database(user_query, "temp.db")

        st.success("Done")

        st.markdown("### Result")
        st.markdown(f"**{database_response}**")