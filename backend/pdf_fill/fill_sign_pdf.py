from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
import io

def fill_sign_pdf(data: dict):
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    c.setFont("Helvetica", 9)

    c.drawString(320,630, data.get("post_name", ""))
    c.drawString(400,590, data.get("candidate_name", ""))
    c.drawString(400,575, data.get("father_husband", ""))
    y = 690 
    for line in data.get("address", "").split("\n"): 
        c.drawString(400,550, line) 
        y -= 12
    c.drawString(400,520, data.get("age_dob", ""))
    c.drawString(400,485, data.get("community", ""))

    quota = data.get("quota","").upper()
    if quota == "P":
        c.drawString(400,460,"✓")
    elif quota == "NP":
        c.drawString(500,460,"✓")

    c.drawString(400,420, data.get("edu_qualification", ""))
    c.drawString(400,370, data.get("tech_qualification", ""))
    c.drawString(400,325, data.get("experience", ""))
    c.drawString(400,280, data.get("employment_no", ""))

    c.drawString(120,120, data.get("place", ""))

    c.save()
    packet.seek(0)

    base = PdfReader("backend/pdf/sign_interpreter.pdf")
    overlay = PdfReader(packet)

    writer = PdfWriter()
    page = base.pages[0]
    page.merge_page(overlay.pages[0])
    writer.add_page(page)

    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return output
