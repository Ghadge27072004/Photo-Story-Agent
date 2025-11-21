# streamlit_app/app.py
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from crew.orchestrator import Orchestrator
from crew.config import STORY_STYLES, DEFAULT_LANGUAGE

st.set_page_config(page_title="Photo Story Agent", layout="wide")
st.title("📸 Photo Story Agent")

# session orchestrator
if "orch" not in st.session_state:
    st.session_state.orch = Orchestrator()

orch = st.session_state.orch

with st.sidebar:
    st.header("Settings")
    st.markdown("**Story styles** and options")
    add_reset = st.button("Clear story history")
    if add_reset:
        orch.reset_context()
        st.rerun()

col1, col2 = st.columns([2, 1])

with col1:
    uploaded = st.file_uploader("Upload one or more images", type=["png","jpg","jpeg"], accept_multiple_files=True)
    styles_full = STORY_STYLES + ["horror","scifi","kids","poem"]
    style = st.selectbox("Story style", styles_full, index=0)
    language = st.selectbox("Output language", ["English"], index=0)
    make_audio = st.checkbox("Generate audio narration (MP3)", value=False)
    make_pdf = st.checkbox("Generate PDF", value=False)

    if st.button("Generate Story"):
        if not uploaded:
            st.warning("Upload at least one image.")
        else:
            with st.spinner("Processing images..."):
                result = orch.generate_photo_story(uploaded, style=style, language=language, make_audio=make_audio, make_pdf=make_pdf)
            st.success("Story generated!")
            st.markdown("### Story")
            st.write(result["story"])

            st.download_button("Download TXT", result["story"], file_name="photo_story.txt")

            if result.get("audio_path"):
                try:
                    with open(result["audio_path"], "rb") as f:
                        audio_bytes = f.read()
                    st.audio(audio_bytes, format="audio/mp3")
                    st.download_button("Download MP3", audio_bytes, file_name="photo_story.mp3")
                except Exception as e:
                    st.error(f"Audio error: {e}")

            if result.get("pdf_path"):
                try:
                    with open(result["pdf_path"], "rb") as f:
                        pdf_bytes = f.read()
                    st.download_button("Download PDF", pdf_bytes, file_name="photo_story.pdf")
                except Exception as e:
                    st.error(f"PDF error: {e}")

with col2:
    st.header("Story History")
    if len(orch.context.items) == 0:
        st.info("No history yet.")
    else:
        for i, entry in enumerate(reversed(orch.context.items[-10:])):
            with st.expander(f"{entry['image_name']}"):
                st.write("**Scene:**", entry["analysis"].get("scene","N/A"))
                st.write("**Objects:**", ", ".join(entry["analysis"].get("objects",[])))
                st.write("**Story segment:**")
                st.write(entry["story"][:400] + ("..." if len(entry["story"])>400 else ""))
