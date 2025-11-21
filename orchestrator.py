# crew/orchestrator.py
from crew.agents.vision_agent import VisionAgent
from crew.agents.story_agent import StoryAgent
from crew.agents.style_agent import StyleAgent
from crew.agents.translation_agent import TranslationAgent
from crew.agents.review_agent import ReviewAgent
from crew.context_manager import StoryContext
from crew.tools.pdf_tool import save_story_as_pdf
from crew.agents.voice_agent import generate_audio  # voice_agent will be part of agents folder later

class Orchestrator:
    def __init__(self):
        self.vision = VisionAgent()
        self.story = StoryAgent()
        self.style = StyleAgent()
        self.translate = TranslationAgent()
        self.review = ReviewAgent()
        self.context = StoryContext()

    def generate_photo_story(self, image_files, style="creative", language="en", make_audio=False, make_pdf=False):
        files = image_files if isinstance(image_files, (list,tuple)) else [image_files]

        for f in files:
            fname = getattr(f, "name", f"image_{len(self.context.items)+1}")
            try:
                f.seek(0)
            except Exception:
                pass

            analysis = self.vision.analyze(f)
            base = self.story.generate(analysis)
            styled = self.style.apply_style(base, style)
            reviewed = self.review.edit(styled)  # final polish
            if language and language.lower() != "en":
                reviewed = self.translate.translate(reviewed, language)
            self.context.add_entry(fname, analysis, reviewed)

        final_story = self.context.get_full_story()
        audio_path = None
        pdf_path = None
        if make_audio:
            audio_path = generate_audio(final_story, prefer_offline=True, lang=language)
        if make_pdf:
            pdf_path = save_story_as_pdf(final_story, title="Photo Story")
        return {"story": final_story, "audio_path": audio_path, "pdf_path": pdf_path}

    def reset_context(self):
        self.context.clear()
