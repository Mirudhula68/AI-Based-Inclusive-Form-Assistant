from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
import io, os

PAGE_WIDTH, PAGE_HEIGHT = A4

def generate_labour_grid_preview():
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    c.setFont("Helvetica", 7)

    # draw grid dots + coordinates
    for x in range(40, int(PAGE_WIDTH), 40):
        for y in range(40, int(PAGE_HEIGHT), 40):
            c.drawString(x, y, f"({x},{y})")

    c.save()
    packet.seek(0)

    base_pdf = PdfReader("backend/pdf/labour_form.pdf")
    overlay_pdf = PdfReader(packet)

    writer = PdfWriter()
    page = base_pdf.pages[0]
    page.merge_page(overlay_pdf.pages[0])
    writer.add_page(page)

    output = "backend/pdf/labour_grid_preview.pdf"
    with open(output, "wb") as f:
        writer.write(f)

    return os.path.abspath(output)
