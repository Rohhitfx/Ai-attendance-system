import streamlit as st


def header_home():
    st.markdown("""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:30px">
            <h1 style='text-align:center; color:#E0E3FF'>AI<br/>ATTENDANCE<br/>SYSTEM</h1>
        </div>
                """, unsafe_allow_html=True)


def header_dashboard():
    st.markdown("""
        <div style="display:flex; align-items:center; justify-content:center; gap:10px">
            <h2 style='text-align:center; color:#5865F2'>AI ATTENDANCE SYSTEM</h2>
        </div>
                """, unsafe_allow_html=True)
