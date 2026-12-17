def apply_styles(st):
    st.markdown("""
    <style>
    .stApp {background: #f5f7fb;}
    [data-testid="stSidebar"] {background: #111c31;}
    [data-testid="stSidebar"] * {color: #edf2fa !important;}
    .hero {padding: 1.4rem 1.6rem; border-radius: 18px; background: linear-gradient(120deg,#15243c,#315b8f); color:white; margin-bottom:1rem;}
    .metric-card {background:white; padding:1rem; border:1px solid #e7ebf2; border-radius:14px;}
    </style>
    """, unsafe_allow_html=True)
