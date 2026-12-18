# AI Attendance System

A web app that takes classroom attendance using **face recognition** and **voice recognition**. A teacher uploads a class photo or records students saying "present", and the app marks who is there.

Built with Python and Streamlit.

> Add a screenshot here, for example: `![Home screen](screenshots/home.png)`

## What it does

**For teachers**
- Register and log in with a username and password
- Create subjects and share a join code or QR code with students
- Take attendance from a class photo (camera or uploaded images)
- Take attendance by voice (record students answering one by one, or a bulk recording)
- Review attendance records for each subject

**For students**
- Register with a face photo (voice sample is optional)
- Log in with Face ID
- Join a subject with a code or link
- View enrolled subjects and their own attendance

## How it works

| Part | Approach |
|------|----------|
| Face detection and encoding | dlib detects faces and creates a 128-number embedding for each face |
| Face matching | An SVM classifier (scikit-learn) predicts the student, then a distance check (threshold 0.6) confirms the match |
| Voice matching | Resemblyzer creates a voice embedding, matched by similarity (threshold 0.65) |
| Bulk voice | Audio is split on silence (librosa) and each segment is matched separately |
| Database | Supabase (tables: teachers, students, subjects, subject_students, attendance_logs) |
| Security | Teacher passwords are hashed with bcrypt |
| Join links | QR codes generated with segno |
| UI | Streamlit |

## Project structure

```
app.py                  # entry point
requirements.txt
src/
  screens/              # home, teacher and student screens
  components/           # dialogs and UI parts
  pipelines/            # face_pipeline.py, voice_pipeline.py
  database/             # Supabase connection and queries
  ui/                   # base layout
```

## Run it locally

You need Python 3.10 or newer and a free [Supabase](https://supabase.com) project.

```bash
git clone https://github.com/YOUR-USERNAME/ai-attendance-system.git
cd ai-attendance-system
pip install -r requirements.txt
```

Create the file `.streamlit/secrets.toml` (see `.streamlit/secrets.toml.example`):

```toml
SUPABASE_URL = "your-supabase-project-url"
SUPABASE_KEY = "your-supabase-key"
```

Create the tables listed above in Supabase, then start the app:

```bash
streamlit run app.py
```

## Tech used

Python, Streamlit, dlib, scikit-learn, Resemblyzer, librosa, Supabase, bcrypt, NumPy, pandas

## Limitations

- Accuracy depends on photo quality, lighting and how many students are enrolled
- Needs a camera and microphone for the full experience
- Built as a learning project, not tested for large-scale use

## Acknowledgements

This project started from the Apna College AI attendance tutorial project. I customised it with my own branding and changes (list your changes here).

## Author

**Rohit Kailas Lande**
MCA student, Deogiri College, Chhatrapati Sambhajinagar
Email: rohhitlandefx@gmail.com
