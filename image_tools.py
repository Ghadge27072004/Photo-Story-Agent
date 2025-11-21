# crew/tools/image_tools.py
from PIL import Image
import io

def load_image(file_obj):
    try:
        img = Image.open(file_obj)
        return img
    except Exception:
        file_obj.seek(0)
        data = file_obj.read()
        return Image.open(io.BytesIO(data))

def resize_image(image, max_size=(800,800)):
    image.thumbnail(max_size)
    return image

def convert_to_rgb(image):
    if image.mode != "RGB":
        return image.convert("RGB")
    return image
