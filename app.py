from ui import load_ui, sidebar

# UI Load
load_ui()
sidebar()

import streamlit as st
from graph import run_graph
from pdf_generator import generate_pdf

# =========================
# HEADER
# =========================

st.markdown("""
<div style='text-align:center;'>

<h1 style='color:white;font-size:60px;'>
🚀 AI Code Reviewer Pro
</h1>

<p style='color:white;font-size:20px;'>
Multi-Agent AI Code Analysis Platform
</p>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# =========================
# CODE INPUT
# =========================

code = st.text_area(
    "💻 Paste Your Python Code",
    height=350,
    placeholder="Paste your Python code here..."
)

# =========================
# ANALYSIS BUTTON
# =========================

if st.button("🚀 Run AI Analysis", use_container_width=True):

    if not code.strip():
        st.warning("⚠ Please paste your code first.")
    else:

        with st.spinner("🤖 Running AI Agents..."):

            result = run_graph(code)

            pdf_path = generate_pdf(result)

        st.success("✅ Analysis Completed Successfully")

        # =========================
        # STATS CARDS
        # =========================

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("🤖 Agents", "7")

        with col2:
            st.metric("🧠 AI Model", "Gemini")

        with col3:
            st.metric("⚡ Status", "Completed")

        st.markdown("---")

        # =========================
        # TABS
        # =========================

        tabs = st.tabs([
            "📊 Analysis",
            "🐞 Bugs",
            "🔒 Security",
            "⚡ Optimization",
            "💡 Suggestions",
            "📄 Report"
        ])

        with tabs[0]:
            st.subheader("📊 Code Analysis")
            st.write(result.get("analysis", "No data"))

        with tabs[1]:
            st.subheader("🐞 Bug Detection")
            st.write(result.get("bugs", "No data"))

        with tabs[2]:
            st.subheader("🔒 Security Review")
            st.write(result.get("security", "No data"))

        with tabs[3]:
            st.subheader("⚡ Performance Optimization")
            st.write(result.get("optimization", "No data"))

        with tabs[4]:
            st.subheader("💡 Improvement Suggestions")
            st.write(result.get("suggestions", "No data"))

        with tabs[5]:
            st.subheader("📄 Final Technical Report")
            st.write(result.get("report", "No data"))

        st.markdown("---")

        # =========================
        # DOWNLOAD PDF
        # =========================

        with open(pdf_path, "rb") as file:
            st.download_button(
                label="⬇ Download PDF Report",
                data=file,
                file_name="AI_Code_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

# =========================
# FOOTER
# =========================

st.markdown("""
<br><br>

<hr>

<center>

<h4>🚀 AI Code Reviewer Pro</h4>

Built with Streamlit • LangGraph • Gemini AI

</center>
""", unsafe_allow_html=True)