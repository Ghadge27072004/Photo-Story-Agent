# crew/context_manager.py
from typing import List

class StoryContext:
    def __init__(self):
        self.items = []

    def add_entry(self, image_name: str, analysis: dict, story: str):
        self.items.append({"image_name": image_name, "analysis": analysis, "story": story})

    def get_full_story(self) -> str:
        return "\n\n".join([e["story"] for e in self.items])

    def clear(self):
        self.items = []

    def history_summaries(self, max_items: int = 10):
        return [f"{i+1}. {e['image_name']} - {e['analysis'].get('scene','unknown')}" for i,e in enumerate(self.items[-max_items:])]
