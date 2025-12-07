**AI Mock Interviewer**

- **Project**: AI Mock Interviewer — practice interviews with an AI that generates questions from your resume and gives feedback.
- **Language**: Python
- **Framework**: Streamlit

**Overview**
- **Purpose**: Provide candidates a quick, interactive way to practice interview questions tailored to their resume, receive scoring and feedback, and iterate on answers.
- **Main App**: The Streamlit entry point is `app.py` located in the project root. It provides navigation to upload a resume, select interview type, and start an interview.

**Features**
- **Resume-based questions**: AI generates interview questions based on the uploaded resume.
- **Multiple interview types**: Technical, HR, General, or Mixed (selectable in the UI).
- **Session tracking**: Tracks resume name, interview type, and number of questions answered in `st.session_state`.
- **Environment-driven API key**: Uses an `NVIDIA_KEY` environment variable for LLM/API access.

**Prerequisites**
- **Python**: 3.8+ recommended.
- **Virtual environment**: Recommended to isolate dependencies.

**Environment Variables**
- **`NVIDIA_KEY`**: Required. The app checks for this key on startup and will stop with an error if not provided.
- Optional: create a `.env` file in the project root with `NVIDIA_KEY=your_key_here` and other secrets as needed.

**Installation**
- Create and activate a virtual environment (Windows PowerShell example):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```


```powershell
pip install streamlit python-dotenv
```

**Run (Development)**
- Start the Streamlit app from the project root (PowerShell):

```powershell
$env:NVIDIA_KEY = "your_key_here"
streamlit run .\app.py
```

- Or create a `.env` file with `NVIDIA_KEY` and run:

```powershell
streamlit run .\app.py
```

**Key Files**
- `app.py`: Streamlit app entrypoint and UI logic (status checks, navigation, session state).
- `pages/`: Additional Streamlit pages for resume upload and interview selection.
- `.env`  : Local environment variables, e.g. `NVIDIA_KEY`.

**Usage Notes & Troubleshooting**
- On startup, the app checks for `NVIDIA_KEY` and calls `st.stop()` with an error if missing — make sure the environment variable is set.
- If Streamlit displays navigation errors, ensure the `pages` folder files exist and are named correctly for `st.switch_page` targets.
- If AI/API calls fail, verify your LLM provider credentials and network access.

**Privacy & Security**
- Resumes may contain personal information. Treat uploaded resumes carefully and avoid committing them to source control.
- Store API keys securely (use environment variables or secret managers).

**Next Steps / Ideas**
- Persist interview history (local DB or cloud storage).
- Add detailed scoring breakdown and exportable reports.
- Add audio/video recording for spoken-answer practice and automated scoring.

---
