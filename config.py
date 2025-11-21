# crew/config.py
import os
from dotenv import load_dotenv
load_dotenv()

CREW_API_KEY = os.getenv("CREW_API_KEY", "")
STORY_STYLES = ["creative", "funny", "emotional", "descriptive"]
DEFAULT_LANGUAGE = "en"
