from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
import io, os

def generate_vehicle_grid():
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    c.setFont("Helvetica", 7)

    # ================= PAGE 1 GRID =================
    for x in range(40, 600, 40):
        for y in range(40, 800, 40):
            c.drawString(x, y, f"{x},{y}")

    c.showPage()  # 🔴 VERY IMPORTANT

    # ================= PAGE 2 GRID =================
    c.setFont("Helvetica", 7)
    for x in range(40, 600, 40):
        for y in range(40, 800, 40):
            c.drawString(x, y, f"{x},{y}")

    c.save()
    packet.seek(0)

    # ================= MERGE =================
    base = PdfReader("backend/pdf/vehicle_form.pdf")
    overlay = PdfReader(packet)

    writer = PdfWriter()

    for i in range(len(base.pages)):
        page = base.pages[i]
        page.merge_page(overlay.pages[i])
        writer.add_page(page)

    out = "backend/pdf/vehicle_grid_preview.pdf"
    with open(out, "wb") as f:
        writer.write(f)

    return os.path.abspath(out)
