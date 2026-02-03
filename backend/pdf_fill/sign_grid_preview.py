from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
import io, os

def generate_sign_grid():
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    c.setFont("Helvetica", 7)

    # Draw grid coordinates
    for x in range(40, 600, 40):
        for y in range(40, 800, 40):
            c.drawString(x, y, f"{x},{y}")

    c.save()
    packet.seek(0)

    base = PdfReader("backend/pdf/sign_interpreter.pdf")
    overlay = PdfReader(packet)

    writer = PdfWriter()
    page = base.pages[0]
    page.merge_page(overlay.pages[0])
    writer.add_page(page)

    out = "backend/pdf/sign_grid_preview.pdf"
    with open(out, "wb") as f:
        writer.write(f)

    return os.path.abspath(out)
