# crew/agents/style_agent.py
try:
    from crewai import CrewClient
    CREW_PRESENT = True
except Exception:
    CREW_PRESENT = False

from crew.config import CREW_API_KEY
from crew.tools.text_tools import clean_text, truncate_text

class StyleAgent:
    def __init__(self):
        self.use_crew = CREW_PRESENT and CREW_API_KEY
        if self.use_crew:
            self.client = CrewClient(api_key=CREW_API_KEY)

    def apply_style(self, story_text: str, style: str = "creative") -> str:
        story_text = clean_text(story_text)
        style = (style or "creative").lower()

        prompt_style_map = {
            "creative": "Make this story imaginative and rich in detail.",
            "funny": "Rewrite the story in a light-hearted, humorous tone with playful lines.",
            "emotional": "Rewrite the story with emotional depth, focusing on feelings.",
            "descriptive": "Make the story highly descriptive with vivid sensory details.",
            "horror": "Rewrite the story into a short spooky horror scene (suitable for teens).",
            "scifi": "Rewrite the story as a short sci-fi vignette (futuristic details).",
            "kids": "Rewrite the story as a short, simple, child-friendly bedtime story.",
            "poem": "Rewrite the story as a short rhyming poem."
        }

        instruction = prompt_style_map.get(style, prompt_style_map["creative"])

        if self.use_crew:
            prompt = f"{instruction}\n\nOriginal story:\n{story_text}"
            try:
                resp = self.client.text_completion(model="gpt-5-mini", prompt=prompt, max_tokens=300)
                result = resp.get("text") or resp.get("response") or ""
                return truncate_text(clean_text(result), max_length=1500)
            except Exception:
                pass

        # Fallback transformations:
        if style == "funny":
            return truncate_text(story_text + " It made everyone chuckle at the end.", 1500)
        if style == "emotional":
            return truncate_text("With a heavy heart, " + story_text, 1500)
        if style == "descriptive":
            return truncate_text(story_text + " The colors, textures, and sounds fill the scene.", 1500)
        if style == "horror":
            return truncate_text("Shadows lengthened as " + story_text + " Something watched silently.", 1500)
        if style == "scifi":
            return truncate_text("In a future glimmer, " + story_text + " The machines hummed nearby.", 1500)
        if style == "kids":
            return truncate_text("Once upon a time, " + story_text + " They all slept with a smile.", 1500)
        if style == "poem":
            lines = story_text.split(".")
            poem = "\n".join([l.strip() for l in lines if l.strip()][:6])
            return truncate_text(poem + "\nA little rhyme to end the tale.", 800)

        return truncate_text(story_text, 1500)
