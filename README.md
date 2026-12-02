# NagaraGuard AI — Working Demo

An interactive Streamlit proof-of-concept for urban flood-risk and road-risk analytics.

## Run locally (Windows)

1. Install Python 3.10 or newer.
2. Extract this ZIP.
3. Open PowerShell in this folder.
4. Run:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens in your browser, usually at `http://localhost:8501`.

## Deploy a public showcase link with Streamlit Community Cloud

1. Sign in to GitHub and create a new public repository named `NagaraGuard-AI`.
2. Upload `app.py` and `requirements.txt` to the repository root.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Select **Create app**, choose your repository, branch `main`, and file `app.py`.
5. Deploy. Streamlit will provide a public `https://....streamlit.app` URL to share with your instructor.

## Important academic note

This is a functional demonstration prototype using an explicit rule-based risk score and illustrative Bengaluru map points. It is **not** a trained or validated ML model, live sensor integration, or operational flood-warning system. The UI labels this clearly. For the final research implementation, replace the scoring function with a trained and evaluated model and connect verified datasets/sensor feeds.
