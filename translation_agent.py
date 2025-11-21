# crew/agents/translation_agent.py
from crew.config import CREW_API_KEY
try:
    from crewai import CrewClient
    CREW_PRESENT = True
except Exception:
    CREW_PRESENT = False

class TranslationAgent:
    def __init__(self):
        self.use_crew = CREW_PRESENT and CREW_API_KEY
        if self.use_crew:
            self.client = CrewClient(api_key=CREW_API_KEY)

    def translate(self, text: str, target_language: str = "en") -> str:
        if not target_language or target_language.lower() == "en":
            return text
        if self.use_crew:
            try:
                prompt = f"Translate to {target_language}: {text}"
                resp = self.client.text_completion(model="gpt-5-mini", prompt=prompt, max_tokens=300)
                return resp.get("text") or text
            except Exception:
                pass
        # fallback: just return original with note
        return f"[Translation ({target_language}) unavailable offline] {text}"
