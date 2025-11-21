# crew/tools/pdf_tool.py
from fpdf import FPDF
import os, tempfile

def save_story_as_pdf(story_text, title="Photo Story", out_path=None):
    if out_path is None:
        out_path = os.path.join(tempfile.gettempdir(), "photo_story.pdf")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 8, title)
    pdf.ln(4)
    pdf.multi_cell(0, 7, story_text)
    pdf.output(out_path)
    return out_path
