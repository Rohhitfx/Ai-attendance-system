import streamlit as st

from src.database.config import is_supabase_configured
from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen
from src.components.dialog_auto_enroll import auto_enroll_dialog
from src.ui.base_layout import style_background_home, style_base_layout


def show_setup_screen():
    style_background_home()
    style_base_layout()
    st.markdown(
        """
        <div style="background:#E0E3FF; padding:2.5rem; border-radius:2rem; max-width:720px; margin:3rem auto; color:#1e293b;">
            <h2 style="color:#5865F2; text-align:center;">AI ATTENDANCE SYSTEM</h2>
            <p style="margin-top:1rem; font-size:1.05rem;">
                This deployment is live, but Supabase credentials are not configured yet.
            </p>
            <p>Add the following keys in <b>Streamlit Community Cloud → App Settings → Secrets</b> (or in <code>.streamlit/secrets.toml</code> / environment variables) and reboot the app:</p>
            <ul>
                <li><code>SUPABASE_URL</code></li>
                <li><code>SUPABASE_KEY</code></li>
            </ul>
            <p style="font-size:0.9rem; color:#475569;">
                Optional: set <code>APP_URL</code> to your live app URL (e.g., <code>https://your-app.streamlit.app</code>) so QR codes and join links point directly to your deployment.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main():
    st.set_page_config(
        page_title='AI Attendance System - Faster attendance using face and voice recognition',
        page_icon="📸"
    )

    if not is_supabase_configured():
        show_setup_screen()
        st.stop()

    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    match st.session_state['login_type']:
        case 'teacher':
            teacher_screen()

        case 'student':
            student_screen()
        
        case None:
            home_screen()


    join_code = st.query_params.get('join-code')
    if join_code:
        if st.session_state.login_type != 'student':
            st.session_state.login_type = 'student'
            st.rerun()
        if st.session_state.get('is_logged_in') and st.session_state.get('user_role') == 'student':
            auto_enroll_dialog(join_code)
main()
