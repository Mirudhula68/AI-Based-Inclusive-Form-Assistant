from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
import io

def fill_pension_pdf(data: dict):
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("Helvetica", 9)

    # -------- PAGE 1 --------
    can.drawString(400, 620, data.get("name", ""))
    can.drawString(400, 580, data.get("father_name", ""))
    can.drawString(400, 540, data.get("designation", ""))
    can.drawString(400, 520, data.get("grade", ""))
    can.drawString(400, 500, data.get("religion", ""))

    can.drawString(400, 460, data.get("ppo", ""))
    can.drawString(400, 420, data.get("gpf", ""))

    can.drawString(180, 360, data.get("dob", ""))
    can.drawString(300, 360, data.get("doj", ""))
    can.drawString(410, 360, data.get("dor", ""))

    can.drawString(400, 340, data.get("present_address", ""))
    can.drawString(400, 270, data.get("mobile", ""))

    can.drawString(360, 250, data.get("retirement_address", ""))
    can.drawString(360, 210, data.get("payment_place", ""))

    can.drawString(360, 140, data.get("commuted", ""))
    can.drawString(400, 90, data.get("fraction", ""))

    can.showPage()

    # -------- PAGE 2 --------
    can.drawString(360, 720, data.get("military_pension", "")) 
    can.drawString(400, 700, data.get("military_ppo", "")) 
    can.drawString(420,670, data.get("military_treasury", "")) 
    can.drawString(360,640, data.get("military_family_option", ""))
    can.drawString(180, 480, data.get("family_pensioner", ""))
    can.drawString(280, 480, data.get("relationship", ""))
    can.drawString(390, 480, data.get("family_dob", ""))
    can.drawString(460, 480, data.get("handicapped", ""))
    can.drawString(400,380, data.get("guardian", ""))

    can.save()
    packet.seek(0)

    base = PdfReader("backend/pdf/pension_form.pdf")
    overlay = PdfReader(packet)

    writer = PdfWriter()
    for i in range(len(base.pages)):
        page = base.pages[i]
        page.merge_page(overlay.pages[i])
        writer.add_page(page)

    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return output
