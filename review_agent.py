# crew/agents/review_agent.py
try:
    from crewai import CrewClient
    CREW_PRESENT = True
except Exception:
    CREW_PRESENT = False

from crew.config import CREW_API_KEY
from crew.tools.text_tools import clean_text, truncate_text

class ReviewAgent:
    def __init__(self):
        self.use_crew = CREW_PRESENT and CREW_API_KEY
        if self.use_crew:
            self.client = CrewClient(api_key=CREW_API_KEY)

    def edit(self, story: str) -> str:
        prompt = f"Polish this short story to improve clarity and grammar while keeping voice:\n\n{story}"
        if self.use_crew:
            try:
                resp = self.client.text_completion(model="gpt-5-mini", prompt=prompt, max_tokens=300)
                return truncate_text(clean_text(resp.get("text") or story), 2000)
            except Exception:
                pass
        return truncate_text(clean_text(story), 2000)
