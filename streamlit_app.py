
import streamlit as st
import runpy
import logging
from pathlib import Path

try:
    app_path = Path(__file__).parent / "main_app.py"
    runpy.run_path(str(app_path), run_name="__main__")

except Exception:
    logging.exception("Application error")

    st.markdown("""
    <div style="
        max-width:550px;
        margin:60px auto;
        padding:40px;
        background:linear-gradient(145deg,#0f172a,#1e293b);
        border:1px solid #475569;
        border-radius:25px;
        text-align:center;
        color:white;
    ">
        <div style="font-size:70px;">🔒</div>

        <h1 style="color:white;">
            Service Unavailable
        </h1>

        <p style="color:#94a3b8;font-size:18px;">
            The application is temporarily unavailable.
            Please contact your service provider to restore access.
        </p>

        <hr style="border-color:#475569;">

        <p style="color:#fbbf24;">
            Access temporarily interrupted
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.stop()
