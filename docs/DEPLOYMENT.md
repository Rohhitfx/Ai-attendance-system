# Streamlit Community Cloud Deployment Guide

> **Live Deployment:** [https://ai-attendance-system-5avg5rgjdw9dtcz6v5tvqn.streamlit.app/](https://ai-attendance-system-5avg5rgjdw9dtcz6v5tvqn.streamlit.app/)

This guide walks through deploying **AI Attendance System** live on [Streamlit Community Cloud](https://share.streamlit.io/) with [Supabase](https://supabase.com/).

## 1. Set Up Supabase

1. Create a new project on [Supabase](https://supabase.com/).
2. Open **SQL Editor** in your Supabase project dashboard.
3. Run the schema script from [`docs/supabase_schema.sql`](supabase_schema.sql) to create all required tables and indexes:
   - `teachers`
   - `students`
   - `subjects`
   - `subject_students`
   - `attendance_logs`
4. Copy your project credentials from **Project Settings → API Keys**:
   - **Project URL** (`SUPABASE_URL`)
   - **Secret / `service_role` Key** (`SUPABASE_KEY`) — since all tables have RLS enabled with no public `anon` policies and Streamlit runs server-side, store the server-side key only inside Streamlit Cloud Secrets (never in client code or Git).

> **Security note:** Never commit `.streamlit/secrets.toml` or real API keys to GitHub. `.gitignore` already excludes it.

## 2. Deploy on Streamlit Community Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub (`Rohhitfx`).
2. Click **Create app** → **Yup, I have an app**.
3. Select:
   - **Repository:** `Rohhitfx/Ai-attendance-system`
   - **Branch:** `main`
   - **Main file path:** `app.py`
   - **App URL (optional):** choose a clean subdomain (for example, `ai-attendance-system-rohit`)
4. Click **Advanced settings**:
   - **Python version:** `3.11` (recommended for best compatibility with `dlib-bin`, `resemblyzer`, and `webrtcvad`)
   - **Secrets:** paste the following TOML (replacing with your actual Supabase values):

```toml
SUPABASE_URL = "https://your-project-ref.supabase.co"
SUPABASE_KEY = "your-supabase-api-key"
APP_URL = "https://ai-attendance-system-5avg5rgjdw9dtcz6v5tvqn.streamlit.app"
```

5. Click **Deploy!**

Streamlit Community Cloud automatically installs:
- System packages from [`packages.txt`](../packages.txt) (`git`, `build-essential`, `libsndfile1`, `ffmpeg`, `libglib2.0-0`)
- Python packages from [`requirements.txt`](../requirements.txt)
- UI & server settings from [`.streamlit/config.toml`](../.streamlit/config.toml)

## 3. Post-Deployment Checklist

- [ ] Confirm the home screen loads with **Student Portal** and **Teacher Portal**.
- [ ] If the app shows the **Supabase setup screen**, verify `SUPABASE_URL` and `SUPABASE_KEY` under **App Settings → Secrets**, then click **Reboot app**.
- [ ] Register a teacher account and create a test subject.
- [ ] Open **Share Code** and confirm the generated QR code and join URL use your live `APP_URL`.
- [ ] Register a student with camera Face ID (and optional voice sample).
- [ ] Test photo-based and voice-based attendance logging and verify rows appear in Supabase `attendance_logs`.
- [ ] Paste your final live URL at the top of [`README.md`](../README.md) and in the GitHub repository's **About → Website** field.

## Troubleshooting

| Issue | Fix |
|---|---|
| `webrtcvad` or `face_recognition_models` build fails | Make sure **Python version** is set to `3.11` in Advanced settings and `packages.txt` includes `build-essential` and `git`. |
| First cold start is slow | Normal — `dlib` face models and `resemblyzer` voice encoder load once and stay cached via `@st.cache_resource`. |
| Audio upload / voice recognition fails | Ensure `ffmpeg` and `libsndfile1` are installed from `packages.txt`, and grant microphone permission in the browser (HTTPS required — Streamlit Cloud provides HTTPS automatically). |
| Camera doesn't open | Allow camera permissions in your browser settings for the `*.streamlit.app` domain. |
| QR code link points to `localhost:8501` | Set `APP_URL = "https://your-app-name.streamlit.app"` in Streamlit Cloud Secrets and reboot the app. |
| `SUPABASE_URL` / setup screen still appears | Double-check TOML key names are uppercase (`SUPABASE_URL`, `SUPABASE_KEY`) and there are no trailing quotes/spaces. |
