# AI Attendance System

[![Live App](https://img.shields.io/badge/Live%20Demo-Streamlit%20Cloud-FF4B4B?logo=streamlit&logoColor=white)](https://ai-attendance-system-5avg5rgjdw9dtcz6v5tvqn.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?logo=supabase&logoColor=white)](https://supabase.com/)
[![GitHub](https://img.shields.io/badge/Repository-Ai--attendance--system-181717?logo=github)](https://github.com/Rohhitfx/Ai-attendance-system)

A web application that automates classroom attendance using **face recognition** and **voice recognition**. Teachers can capture or upload a class photo or record students saying "present", and the system identifies enrolled students and logs attendance to Supabase.

> **Live Demo:** [https://ai-attendance-system-5avg5rgjdw9dtcz6v5tvqn.streamlit.app/](https://ai-attendance-system-5avg5rgjdw9dtcz6v5tvqn.streamlit.app/)

---

## Features

### Teacher Portal
- Register and log in securely (passwords hashed with `bcrypt`)
- Create and manage multiple subjects with sections and student/class counters
- Share subject join codes, deep links (`?join-code=CODE`), and downloadable QR codes
- Take attendance from **classroom photos** (live camera capture or multi-file image upload)
- Take attendance by **voice** (bulk classroom audio split automatically by silence)
- Review and confirm AI-detected results before saving to Supabase
- View session-grouped attendance history and present/total statistics

### Student Portal
- Register with **Face ID** (plus optional voice enrollment for voice attendance)
- Log in using camera-based face recognition
- Join subjects manually via subject code, deep link, or QR code scan
- View enrolled courses, total classes, and attended count
- Unenroll from subjects at any time

---

## Architecture & How It Works

```mermaid
flowchart LR
    U[Teacher / Student Browser] -->|HTTPS| ST[Streamlit Web App]
    ST -->|Face Photo| FP["Face Pipeline\n(dlib + SVM + L2 Distance)"]
    ST -->|Voice Audio| VP["Voice Pipeline\n(librosa + Resemblyzer)"]
    FP -->|128-d Embedding| DB[(Supabase PostgreSQL)]
    VP -->|Voice Embedding| DB
    ST -->|Auth / Subjects / Logs| DB
    ST -->|QR Code| QR["segno\n(?join-code=CODE)"]
```

| Component | Implementation |
|---|---|
| Face detection & encoding | `dlib` frontal face detector + ResNet model producing 128-D face embeddings |
| Face matching | `scikit-learn` linear SVM classifier confirmed with Euclidean distance check (threshold `0.6`) |
| Voice encoding & matching | `Resemblyzer` utterance embeddings matched via dot-product similarity (threshold `0.65`) |
| Bulk voice segmentation | `librosa.effects.split` (`top_db=30`) splits recordings into segments (`>= 0.5s`) and matches each speaker |
| Database | Supabase PostgreSQL (`teachers`, `students`, `subjects`, `subject_students`, `attendance_logs`) |
| Password security | `bcrypt` salted hashing for teacher credentials |
| Join links & QR codes | Dynamic `APP_URL` resolution + `segno` PNG QR code generator |
| UI & theming | Streamlit with custom layout and `.streamlit/config.toml` |

---

## Project Structure

```text
Ai-attendance-system/
├── app.py                        # Entry point, routing, and setup check
├── requirements.txt              # Python dependencies (CPU-only PyTorch index + dlib-bin)
├── packages.txt                  # System apt packages for Streamlit Community Cloud
├── .streamlit/
│   ├── config.toml               # Streamlit server and theme configuration
│   └── secrets.toml.example      # Example local secrets template
├── docs/
│   ├── DEPLOYMENT.md             # Step-by-step live deployment & troubleshooting guide
│   └── supabase_schema.sql       # SQL schema script for Supabase setup
└── src/
    ├── components/               # Dialogs (enroll, share QR, photo/voice attendance), header, footer, cards
    ├── database/
    │   ├── config.py             # Secret loader (env vars / st.secrets) & Supabase client
    │   └── db.py                 # Database queries and bcrypt helpers
    ├── pipelines/
    │   ├── face_pipeline.py      # dlib loading, 128-D embeddings, SVM training & prediction
    │   └── voice_pipeline.py     # Resemblyzer encoder, speaker ID & bulk audio processing
    ├── screens/
    │   ├── home_screen.py        # Portal selector (Student / Teacher)
    │   ├── teacher_screen.py     # Teacher auth, dashboard, attendance & records
    │   └── student_screen.py     # Student Face ID auth, registration & enrolled subjects
    └── ui/
        └── base_layout.py        # Custom CSS styling and theme rules
```

---

## Database Schema

Run [`docs/supabase_schema.sql`](docs/supabase_schema.sql) in the **Supabase SQL Editor** to create all required tables:

| Table | Purpose |
|---|---|
| `teachers` | Teacher accounts (`teacher_id`, `username`, `password` bcrypt hash, `name`) |
| `students` | Student profiles with JSONB `face_embedding` and optional `voice_embedding` |
| `subjects` | Courses owned by teachers (`subject_code`, `name`, `section`, `teacher_id`) |
| `subject_students` | Many-to-many enrollments between students and subjects |
| `attendance_logs` | Timestamped present/absent logs per student and subject |

---

## Configuration

The app reads configuration from **environment variables** first, then **`st.secrets`** (Streamlit Community Cloud Secrets or `.streamlit/secrets.toml`):

| Variable / Secret | Required | Description |
|---|---|---|
| `SUPABASE_URL` | Yes | Your Supabase project URL (`https://<ref>.supabase.co`) |
| `SUPABASE_KEY` | Yes | Your Supabase API key |
| `APP_URL` | No | Public base URL used in QR codes and join links (defaults to `http://localhost:8501`) |

If `SUPABASE_URL` or `SUPABASE_KEY` is missing, the app renders a guided setup screen instead of crashing on startup.

---

## Run Locally

### Prerequisites
- Python **3.10–3.13** (Python **3.11** recommended to match Streamlit Cloud)
- A free [Supabase](https://supabase.com/) project initialized with [`docs/supabase_schema.sql`](docs/supabase_schema.sql)
- System libraries for audio/git (`git`, `ffmpeg`, `libsndfile1`)

### Steps

```bash
git clone https://github.com/Rohhitfx/Ai-attendance-system.git
cd Ai-attendance-system
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml` from the example template:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Fill in your credentials:

```toml
SUPABASE_URL = "https://your-project-ref.supabase.co"
SUPABASE_KEY = "your-supabase-api-key"
APP_URL = "http://localhost:8501"
```

Start the app:

```bash
streamlit run app.py
```

---

## Live Deployment (Streamlit Community Cloud)

See [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) for the complete walkthrough. Quick summary:

1. Push this repo to GitHub (`Rohhitfx/Ai-attendance-system`, branch `main`).
2. Visit [share.streamlit.io](https://share.streamlit.io/) and create a new app pointing to `app.py`.
3. Under **Advanced settings**, select **Python 3.11** and add `SUPABASE_URL`, `SUPABASE_KEY`, and `APP_URL` in **Secrets**.
4. Deploy — `packages.txt`, `requirements.txt`, and `.streamlit/config.toml` are picked up automatically.

---

## Tech Stack

- **Frontend / App Framework:** Streamlit
- **Face Recognition:** dlib (`dlib-bin`), `face_recognition_models`, scikit-learn (`SVC`)
- **Voice Recognition:** Resemblyzer, librosa, PyTorch (CPU)
- **Database:** Supabase (PostgreSQL)
- **Security & Utilities:** bcrypt, NumPy, pandas, Pillow, segno

---

## Limitations

- Recognition accuracy depends on lighting, photo resolution, camera angle, and background noise
- Camera and microphone access requires HTTPS in modern browsers (provided automatically on Streamlit Community Cloud)
- First load takes slightly longer while `dlib` and `Resemblyzer` models initialize into Streamlit's cache
- Built as an educational/portfolio project rather than a large-scale institutional deployment

---

## Author

**Rohit Kailas Lande**
MCA Student, Deogiri College, Chhatrapati Sambhajinagar
- Email: [rohhitlandefx@gmail.com](mailto:rohhitlandefx@gmail.com)
- GitHub: [@Rohhitfx](https://github.com/Rohhitfx)
