# Photo Story Agent — Multi-Agent (CrewAI)

Advanced multi-agent system: Vision → Story → Style → Translation → Review.
Streamlit UI: upload images, choose style, get story, audio, and PDF.

## Run
1. Create venv: `python -m venv venv`
2. Activate: `.\venv\Scripts\activate`
3. Install: `pip install -r requirements.txt`
4. Copy `.env.example` -> `.env` and add `CREW_API_KEY`
5. Run: `streamlit run streamlit_app/app.py`
