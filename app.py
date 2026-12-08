import os
import streamlit as st
from google import genai

# -------------------- PAGE --------------------
st.set_page_config(
    page_title="RAY AI | Your Smart Study Companion",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="auto",
)

# -------------------- THEME + RESPONSIVE CSS --------------------
st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp { background:#111225; color:#F5F4FF; }
[data-testid="stSidebar"] { background:#17182D; border-right:1px solid #303151; }
h1,h2,h3,h4 { color:#F5F4FF !important; }
p, label, .stCaption { color:#C4C3D8; }
.brand { font-size:34px; font-weight:850; letter-spacing:5px; color:#fff; }
.brand-symbol { color:#9270FF; }
.hero {
  background:linear-gradient(120deg,#242044,#30265B);
  border:1px solid #494078; border-radius:22px;
  padding:clamp(22px,4vw,38px); margin-bottom:22px;
}
.hero-kicker { color:#C4B5FD; letter-spacing:2px; font-size:12px; font-weight:700; }
.hero h1 { font-size:clamp(30px,5vw,46px); margin:12px 0 8px; }
.hero p { color:#D0C9E9; font-size:17px; margin:0; }
.ray-card {
  background:#1C1D35; border:1px solid #303151; border-radius:18px;
  padding:22px; min-height:160px; height:100%;
}
.ray-card .icon { font-size:30px; }
.ray-card h3 { margin:10px 0 6px; }
.ray-card p { color:#B9B7D0; }
div.stButton > button {
  background:#9270FF; color:#fff; border:0; border-radius:12px;
  font-weight:650; padding: .65rem 1rem;
}
div.stButton > button:hover { background:#7958E8; color:#fff; border:0; }
[data-testid="stChatMessage"] {
  background:#1C1D35; border:1px solid #303151; border-radius:16px;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li { color:#F5F4FF !important; }
[data-testid="stChatInput"] {
  background:#1C1D35 !important; border:1px solid #454567 !important;
  border-radius:15px !important;
}
[data-testid="stChatInput"] textarea {
  color:#fff !important; -webkit-text-fill-color:#fff !important;
  caret-color:#9270FF !important;
}
[data-testid="stChatInput"] textarea::placeholder {
  color:#A5A4BD !important; -webkit-text-fill-color:#A5A4BD !important;
}
.stTextInput input, .stTextArea textarea {
  background:#1C1D35 !important; color:#fff !important;
  -webkit-text-fill-color:#fff !important;
}
[data-baseweb="select"] > div {
  background:#1C1D35 !important; color:#fff !important;
}
[data-testid="stMetric"] {
  background:#1C1D35; border:1px solid #303151;
  border-radius:14px; padding:14px;
}
hr { border-color:#303151; }
.small-muted { color:#9694B2; font-size:12px; text-align:center; padding:12px; }
/* Keep the desktop layout unchanged; adapt the app on phones/tablets. */
@media (max-width: 768px) {
  /* Use the full available phone width and prevent horizontal page overflow. */
  .main .block-container {
    padding-left: 1rem !important;
    padding-right: 1rem !important;
    width: 100% !important;
    max-width: 100% !important;
  }
  [data-testid="stAppViewContainer"],
  [data-testid="stMain"],
  section.main,
  .stApp {
    max-width: 100vw !important;
    overflow-x: hidden !important;
  }

  /* Streamlit's desktop columns become a vertical stack on narrow screens. */
  [data-testid="stHorizontalBlock"] {
    flex-direction: column !important;
    align-items: stretch !important;
    gap: 0.75rem !important;
  }
  [data-testid="column"],
  [data-testid="stColumn"] {
    width: 100% !important;
    min-width: 0 !important;
    max-width: 100% !important;
    flex: 1 1 100% !important;
  }

  .hero {
    padding: 20px !important;
    border-radius: 17px;
    overflow-wrap: anywhere;
  }
  .hero h1 { font-size: clamp(27px, 8vw, 38px) !important; }
  .hero p { font-size: 15px !important; }
  .ray-card {
    min-height: unset !important;
    height: auto !important;
    margin-bottom: 10px;
    padding: 18px !important;
    overflow-wrap: anywhere;
  }

  /* Inputs, chat box, and buttons should fit the screen. */
  .stTextInput, .stTextArea, [data-testid="stChatInput"],
  [data-testid="stChatInput"] > div {
    width: 100% !important;
    max-width: 100% !important;
    min-width: 0 !important;
  }
  div.stButton, div.stDownloadButton,
  div.stButton > button, div.stDownloadButton > button {
    max-width: 100% !important;
  }
  [data-testid="stChatInput"] textarea {
    font-size: 16px !important;
  }
  h1 { font-size: clamp(28px, 8vw, 38px) !important; }
  h2 { font-size: clamp(23px, 6vw, 30px) !important; }
  h3 { font-size: 20px !important; }

  /* Allow long AI answers and code snippets to wrap instead of widening the page. */
  [data-testid="stMarkdownContainer"],
  [data-testid="stMarkdownContainer"] p,
  [data-testid="stMarkdownContainer"] li {
    overflow-wrap: anywhere;
    word-break: normal;
  }
  pre, code {
    max-width: 100% !important;
    white-space: pre-wrap !important;
    overflow-wrap: anywhere !important;
  }
  .small-muted { padding: 10px 4px; }
}

/* Slightly tighter spacing on very small phones. */
@media (max-width: 420px) {
  .main .block-container {
    padding-left: 0.75rem !important;
    padding-right: 0.75rem !important;
  }
  .hero { padding: 17px !important; }
  .ray-card { padding: 15px !important; }
}
/* RAY - Streamlit Header Fix */
header[data-testid="stHeader"] {
    background: #111225 !important;
    border-bottom: 1px solid #292744 !important;
}

div[data-testid="stToolbar"] {
    background: #111225 !important;
}

div[data-testid="stDecoration"] {
    background: #9270FF !important;
}

/* Improve muted text contrast */
div[data-testid="stText"] {
    color: #A5A4BD !important;
}
/* RAY - Bottom Chat Bar Fix */
div[data-testid="stBottom"] {
    background-color: #111225 !important;
}

div[data-testid="stBottom"] > div {
    background-color: #111225 !important;
}

div[data-testid="stChatInput"] {
    background-color: #1C1D35 !important;
    border: 1px solid #9270FF !important;
    border-radius: 12px !important;
}

div[data-testid="stChatInput"] textarea {
    color: #F5F4FF !important;
    caret-color: #C4B5FD !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #A5A4BD !important;
}
/* RAY - Complete AI Tutor Input Styling */
div[data-testid="stChatInput"] {
    background: #1C1D35 !important;
    border: 1px solid #9270FF !important;
    border-radius: 15px !important;
}

div[data-testid="stChatInput"] [data-baseweb="textarea"],
div[data-testid="stChatInput"] [data-baseweb="base-input"],
div[data-testid="stChatInput"] [data-baseweb="textarea"] > div {
    background: #1C1D35 !important;
    background-color: #1C1D35 !important;
    border: none !important;
    box-shadow: none !important;
}

div[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #F5F4FF !important;
    -webkit-text-fill-color: #F5F4FF !important;
    caret-color: #C4B5FD !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #A5A4BD !important;
    -webkit-text-fill-color: #A5A4BD !important;
}
}
</style>
""", unsafe_allow_html=True)

# -------------------- SESSION STATE --------------------
defaults = {
    "messages": [],
    "notes_result": "",
    "quiz_result": "",
    "requests_this_session": 0,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# -------------------- API SETUP --------------------
def get_api_key():
    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GEMINI_API_KEY", "")

API_KEY = get_api_key()
MODEL = "gemini-3.5-flash-lite"

def ask_ray(prompt):
    import time

    if not API_KEY:
        raise RuntimeError(
            "Gemini API key is missing. Add GEMINI_API_KEY to "
            ".streamlit/secrets.toml locally or to Streamlit Cloud Secrets."
        )

    if st.session_state.requests_this_session >= 30:
        raise RuntimeError(
            "This session has reached its 30-request safety limit. "
            "Start a fresh session later."
        )

    client = genai.Client(api_key=API_KEY)

    for attempt in range(4):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            answer = getattr(response, "text", None)

            if not answer:
                raise RuntimeError(
                    "The AI returned an empty response. Please try again."
                )

            st.session_state.requests_this_session += 1
            return answer

        except RuntimeError:
            raise

        except Exception as error:
            error_code = getattr(error, "code", None)
            error_text = str(error)

            temporary_error = (
                error_code in [429, 500, 502, 503, 504]
                or any(code in error_text for code in [
                    "429", "500", "502", "503", "504"
                ])
            )

            if not temporary_error:
                raise

            if attempt == 3:
                raise RuntimeError(
                    "Gemini is currently busy. Please wait a minute "
                    "and try again."
                ) from error

            time.sleep(2 ** attempt)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.markdown(
        '<div class="brand"><span class="brand-symbol">✦</span> RAY</div>',
        unsafe_allow_html=True,
    )
    st.caption("LEARN BRIGHTER. THINK BIGGER.")
    st.divider()
    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "AI Tutor", "Smart Notes", "Practice Zone"],
        label_visibility="visible",
    )
    st.divider()
    st.markdown("### Your learning profile")
    student_name = st.text_input("Your name", value="Student", max_chars=30)
    board = st.selectbox("Board", ["CBSE", "ICSE", "State Board"])
    student_class = st.selectbox("Class", ["9", "10", "11", "12"], index=1)
    subject = st.selectbox(
        "Subject",
        ["All Subjects", "Mathematics", "Science", "English",
         "Social Science", "Computer Science"],
    )
    st.divider()
    st.caption("✦ Powered by Gemini AI")
    st.caption("RAY · Version 3.0")

# -------------------- DASHBOARD --------------------
if page == "Dashboard":
    st.header("RAY AI - Your Smart Study Companion")
    st.text(
    "Learn smarter with RAY AI. Get AI-powered tutoring, "
    "smart notes, personalised practice and study assistance."
    )
    st.markdown("""
<div class="hero">
  <div class="hero-kicker">✦ YOUR PERSONAL LEARNING SPACE</div>
  <h1>Welcome to RAY.</h1>
  <p>Learn brighter. Think bigger. Your journey to smarter learning starts here.</p>
</div>
""", unsafe_allow_html=True)

    st.subheader(f"Hey, {student_name} 👋")
    st.caption(f"Class {student_class} · {board} Board · {subject}")
    st.markdown("### Explore your learning tools")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""<div class="ray-card"><div class="icon">🤖</div>
<h3>AI Tutor</h3><p>Ask questions and understand concepts step by step.</p></div>""",
                    unsafe_allow_html=True)
    with c2:
        st.markdown("""<div class="ray-card"><div class="icon">📝</div>
<h3>Smart Notes</h3><p>Turn a chapter or topic into clear revision notes.</p></div>""",
                    unsafe_allow_html=True)
    with c3:
        st.markdown("""<div class="ray-card"><div class="icon">🎯</div>
<h3>Practice Zone</h3><p>Create questions to check what you have learned.</p></div>""",
                    unsafe_allow_html=True)
    st.write("")
    st.info("💡 Tip: Ask RAY to teach a topic from the basics, then try a practice set.")
    st.markdown('<div class="small-muted">✦ RAY · Learn brighter. Think bigger.</div>',
                unsafe_allow_html=True)

# -------------------- AI TUTOR --------------------
elif page == "AI Tutor":
    st.title("✦ AI Tutor")
    st.caption("Ask about a topic, a question, or a concept you want explained.")
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Ask RAY anything about your studies...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        history = "\n".join(
            f'{m["role"]}: {m["content"]}'
            for m in st.session_state.messages[-10:]
        )
        full_prompt = f"""
You are RAY, a patient, accurate study tutor.
Student class: {student_class}; board: {board}; subject: {subject}.
Teach at the student's level, start from basics when useful, use examples,
show working for maths/science, and clearly say when you are unsure.
Do not invent textbook quotations or claim certainty without basis.
Conversation:
{history}
Answer the latest student message.
"""
        with st.chat_message("assistant"):
            with st.spinner("RAY is thinking..."):
                try:
                    answer = ask_ray(full_prompt)
                    st.markdown(answer)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer}
                    )
                except Exception as exc:
                    st.error(str(exc))
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

# -------------------- SMART NOTES --------------------
elif page == "Smart Notes":
    st.title("📝 Smart Notes")
    st.caption("Generate organised notes for revision or deeper understanding.")
    topic = st.text_input("Chapter or topic", placeholder="Example: Electricity")
    style = st.selectbox(
        "Notes style",
        ["Quick revision notes", "Detailed notes",
         "Exam-focused notes", "Beginner-friendly explanation"],
    )
    if st.button("Generate Notes", use_container_width=True):
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            prompt = f"""
Create {style.lower()} for the topic "{topic}".
Student class: {student_class}; board: {board}; subject: {subject}.
Use clear headings, definitions, key ideas, examples, and formulas where relevant.
Keep the level appropriate and flag any syllabus-specific uncertainty.
"""
            with st.spinner("Creating your notes..."):
                try:
                    st.session_state.notes_result = ask_ray(prompt)
                except Exception as exc:
                    st.error(str(exc))
    if st.session_state.notes_result:
    st.divider()

    import re

    notes = st.session_state.notes_result

    # Fix escaped formatting and line breaks
    notes = notes.replace("\\n", "\n")
    notes = notes.replace("\\t", "    ")
    notes = notes.replace("\\\\", "\\")

    # Restore Markdown formatting
    notes = re.sub(r"\\([#*_|`])", r"\1", notes)

    # Convert LaTeX delimiters to Streamlit-compatible math
    notes = notes.replace("\\(", "$")
    notes = notes.replace("\\)", "$")
    notes = notes.replace("\\[", "$$")
    notes = notes.replace("\\]", "$$")

    st.markdown(notes)

    st.download_button(
        "Download notes as TXT",
        data=notes,
        file_name="RAY_study_notes.txt",
        mime="text/plain",
    )
# -------------------- PRACTICE ZONE --------------------
elif page == "Practice Zone":
    st.title("🎯 Practice Zone")
    st.caption("Generate a practice set with answers and explanations.")
    topic = st.text_input("Topic to practise", placeholder="Example: Quadratic Equations")
    difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"])
    count = st.selectbox("Number of questions", [5, 10, 15])
    if st.button("Generate Practice Set", use_container_width=True):
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            prompt = f"""
Create {count} multiple-choice practice questions on "{topic}".
Difficulty: {difficulty}. Student class: {student_class}; board: {board}.
Subject: {subject}.
For each question give four options A-D, then the correct answer and
a short explanation. Keep questions age-appropriate and educational.
Do not include ambiguous questions.
"""
            with st.spinner("Preparing your practice set..."):
                try:
                    st.session_state.quiz_result = ask_ray(prompt)
                except Exception as exc:
                    st.error(str(exc))
    if st.session_state.quiz_result:
        st.divider()
        st.markdown(st.session_state.quiz_result)
        st.download_button(
            "Download practice set as TXT",
            data=st.session_state.quiz_result,
            file_name="RAY_practice_set.txt",
            mime="text/plain",
        )

# -------------------- FOOTER --------------------
st.divider()
st.markdown(
    '<div class="small-muted">✦ RAY · Learn brighter. Think bigger.</div>',
    unsafe_allow_html=True,
)
