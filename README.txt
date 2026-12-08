# RAY — Learn Brighter. Think Bigger.

## Included
- `app.py`: complete Streamlit app (dashboard, AI Tutor, Smart Notes, Practice Zone)
- `requirements.txt`: Python dependencies
- `.gitignore`: keeps local secrets out of Git
- `.streamlit/secrets.toml.example`: example only; rename to `secrets.toml` locally

## 1) Local setup (Windows)
1. Extract this ZIP.
2. Open the extracted `RAY_complete` folder in File Explorer.
3. Click the address bar, type `cmd`, and press Enter.
4. Run:
   `python -m pip install -r requirements.txt`
5. In the `.streamlit` folder, copy `secrets.toml.example` and rename the copy to `secrets.toml`.
6. Open `secrets.toml` and replace the placeholder with your own Gemini API key. Never share it or upload it to GitHub.
7. Run:
   `python -m streamlit run app.py`

## 2) Test before publishing
- Open Dashboard.
- Open AI Tutor and ask a harmless school question.
- Generate Smart Notes for a familiar chapter.
- Generate a 5-question Practice Set.
- Check that the app looks usable in a narrow/mobile browser window.
- If any feature fails, fix it locally before publishing.

## 3) Publish with Streamlit Community Cloud
1. With a parent/guardian's help, create/sign in to GitHub and Streamlit Community Cloud.
2. Create a GitHub repository named `ray-ai`.
3. Upload `app.py`, `requirements.txt`, and `.gitignore`.
4. Do NOT upload `.streamlit/secrets.toml` or your API key.
5. In Streamlit Community Cloud choose Create app, select the repository, branch `main`, and main file `app.py`.
6. In Advanced settings → Secrets, paste:
   `GEMINI_API_KEY = "YOUR_REAL_KEY"`
7. Deploy and test the public link.

## Important
- The API key is private. If it is exposed, revoke it and create a new one.
- Public visitors use the same configured API quota. Do not advertise unlimited use.
- This starter app has a per-session request cap, but it is not a full abuse-prevention or authentication system.
- Do not collect passwords, school IDs, addresses, or other sensitive student information.
- A public app is visible to anyone with its link. Get a parent/guardian to help review account, privacy, and publishing settings.
