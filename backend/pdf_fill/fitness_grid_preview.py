from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
import io, os

def generate_fitness_grid():
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    c.setFont("Helvetica", 7)

    for x in range(40, 600, 40):
        for y in range(40, 800, 40):
            c.drawString(x, y, f"{x},{y}")

    c.save()
    packet.seek(0)

    base = PdfReader("backend/pdf/fitness_form.pdf")
    overlay = PdfReader(packet)

    writer = PdfWriter()
    page = base.pages[0]
    page.merge_page(overlay.pages[0])
    writer.add_page(page)

    out = "backend/pdf/fitness_grid_preview.pdf"
    with open(out, "wb") as f:
        writer.write(f)

    return os.path.abspath(out)
