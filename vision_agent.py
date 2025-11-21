# crew/agents/vision_agent.py
from crew.tools.image_tools import load_image, resize_image, convert_to_rgb
from crew.tools.utils import safe_get

try:
    from crewai import CrewClient
    CREW_PRESENT = True
except Exception:
    CREW_PRESENT = False

from crew.config import CREW_API_KEY

class VisionAgent:
    def __init__(self):
        self.use_crew = CREW_PRESENT and CREW_API_KEY
        if self.use_crew:
            self.client = CrewClient(api_key=CREW_API_KEY)

    def analyze(self, file_obj):
        try:
            image = load_image(file_obj)
            image = convert_to_rgb(image)
            image = resize_image(image, max_size=(1024,1024))
        except Exception:
            pass

        # If crew available, send bytes
        if self.use_crew:
            try:
                file_obj.seek(0)
                image_bytes = file_obj.read()
                resp = self.client.vision.analyze_image(image=image_bytes, features=["objects","scene","emotions"])
                objects = [o.get("name") for o in resp.get("objects",[])]
                scene = resp.get("scene","unknown")
                emotions = resp.get("emotions",[])
                return {"objects": objects, "scene": scene, "emotions": emotions}
            except Exception:
                pass

        # Fallback simple heuristic (very basic)
        return {"objects": [], "scene": "indoor/outdoor unknown", "emotions": []}
