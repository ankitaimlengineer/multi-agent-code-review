import streamlit as st


def load_ui():

    st.set_page_config(
        page_title="AI Code Reviewer Pro",
        page_icon="🚀",
        layout="wide"
    )

    st.markdown("""
    <style>

    /* Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"]{
        font-family: 'Poppins', sans-serif;
    }

    /* Background */
    .stApp{
        background:
        radial-gradient(circle at top left, #1e293b 0%, transparent 35%),
        radial-gradient(circle at top right, #312e81 0%, transparent 35%),
        linear-gradient(135deg,#020617,#0f172a,#111827);
    }

    /* Main Area */
    [data-testid="stAppViewContainer"]{
        background: transparent !important;
    }

    [data-testid="stMain"]{
        background: transparent !important;
    }

    .block-container{
        padding-top: 1rem !important;
        background: transparent !important;
    }

    /* Header */
    [data-testid="stHeader"]{
        background: transparent !important;
    }

    /* Toolbar */
    [data-testid="stToolbar"]{
        background: transparent !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"]{
        background: rgba(15,23,42,0.90) !important;
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    /* Text */
    *{
        color:white !important;
    }

    /* Title */
    .title{
        text-align:center;
        font-size:42px;
        font-weight:800;
        color:white;
        margin-bottom:10px;
    }

    /* Subtitle */
    .subtitle{
        text-align:center;
        font-size:18px;
        color:#94a3b8 !important;
        margin-bottom:25px;
    }

    /* Text Area */
    textarea{
        background:#111827 !important;
        color:white !important;
        border-radius:15px !important;
        border:1px solid #334155 !important;
    }

    /* Input */
    .stTextInput input{
        background:#111827 !important;
        color:white !important;
        border-radius:12px !important;
        border:1px solid #334155 !important;
    }

    /* Buttons */
    .stButton > button{
        width:100%;
        height:50px;
        border:none;
        border-radius:12px;
        font-weight:700;
        color:white;
        background:linear-gradient(
            135deg,
            #2563eb,
            #7c3aed
        );
        transition:all .3s ease;
    }

    .stButton > button:hover{
        transform:translateY(-2px);
        box-shadow:0px 0px 25px rgba(124,58,237,.6);
    }

    /* Success Cards */
    [data-testid="stSidebar"] .stAlert{
        background:#111827 !important;
        border:1px solid #334155 !important;
        border-radius:12px !important;
    }

    /* Divider */
    hr{
        border-color:#334155 !important;
    }

    /* Code Blocks */
    pre{
        background:#0f172a !important;
        border-radius:15px !important;
        border:1px solid #334155 !important;
    }

    /* Metric Cards */
    [data-testid="metric-container"]{
        background:#111827;
        border:1px solid #334155;
        padding:15px;
        border-radius:15px;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        """
        <div class="title">
            🤖 AI Multi-Agent Code Review System
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="subtitle">
            Powered by Gemini • LangGraph • Streamlit
        </div>
        """,
        unsafe_allow_html=True
    )


def sidebar():

    with st.sidebar:

        st.markdown("## 🤖 AI Agents")

        st.success("✅ Code Analyzer")
        st.success("✅ Bug Detector")
        st.success("✅ Security Scanner")
        st.success("✅ Optimization Expert")
        st.success("✅ Quality Reviewer")
        st.success("✅ Test Case Generator")
        st.success("✅ Final Summary Agent")

        st.divider()

        st.info("🚀 Version 2.0")

        st.divider()

        st.caption("AI Powered Code Review Platform")