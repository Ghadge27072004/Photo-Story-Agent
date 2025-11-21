# crew/agents/story_agent.py
from crew.config import CREW_API_KEY
try:
    from crewai import CrewClient
    CREW_PRESENT = True
except Exception:
    CREW_PRESENT = False

from crew.tools.text_tools import clean_text, truncate_text

class StoryAgent:
    def __init__(self):
        self.use_crew = CREW_PRESENT and CREW_API_KEY
        if self.use_crew:
            self.client = CrewClient(api_key=CREW_API_KEY)

    def generate(self, analysis: dict) -> str:
        objects = ", ".join(analysis.get("objects", [])) or "some objects"
        scene = analysis.get("scene", "a place")
        emotions = ", ".join(analysis.get("emotions", [])) or "calm mood"

        prompt = (f"Create a short creative story based on this image.\n"
                  f"Scene: {scene}\nObjects: {objects}\nEmotions: {emotions}\n"
                  "Make it imaginative and engaging, 3–6 short paragraphs.")

        if self.use_crew:
            try:
                resp = self.client.text_completion(model="gpt-5-mini", prompt=prompt, max_tokens=400)
                story = resp.get("text") or resp.get("response") or ""
                return truncate_text(clean_text(story), max_length=2000)
            except Exception:
                pass

        # Local fallback (simple)
        local = f"In {scene}, {objects} captured a moment. {emotions.capitalize()} filled the scene as a gentle story unfolded."
        return truncate_text(clean_text(local), max_length=1000)
