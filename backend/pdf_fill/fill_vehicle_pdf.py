from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
import io


def tick(c, x, y):
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "✓")
    c.setFont("Helvetica", 9)


def fill_vehicle_pdf(data: dict):

    # ---------- PAGE 1 ----------
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    c.setFont("Helvetica", 9)

    def draw(x, y, text):
        c.drawString(x, y, str(text))

    # Top section
    draw(120, 650, data.get("to_registering_authority", ""))
    draw(130, 630, data.get("applicant_name", ""))

    draw(360, 600, data.get("registered_number", ""))
    draw(360, 580, data.get("date_of_issue", ""))
    draw(360, 560, data.get("date_of_expiry", ""))
    draw(360, 530, data.get("registering_authority", ""))

    draw(280, 510, data.get("present_address", ""))

    draw(360, 422, data.get("class_of_vehicle", ""))

    # Registration type (tick)
    reg_type = data.get("registration_type", "").lower()
    if reg_type == "new":
        tick(c, 400, 400)
    elif reg_type == "ex-army":
        tick(c, 400, 380)
    elif reg_type == "imported":
        tick(c, 400, 340)

    draw(360, 330, data.get("type_of_body", ""))
    draw(360, 310, data.get("maker_name", ""))
    draw(360, 290, data.get("month_year_manufacture", ""))
    draw(360, 270, data.get("number_of_cylinders", ""))
    draw(360, 240, data.get("cubic_capacity", ""))
    draw(360, 215, data.get("makers_classification", ""))
    draw(360, 200, data.get("chassis_number", ""))
    draw(360, 175, data.get("engine_number", ""))
    draw(360, 160, data.get("seating_capacity", ""))
    draw(360, 135, data.get("unladen_weight", ""))
    draw(360, 115, data.get("fuel_used", ""))

    c.save()
    packet.seek(0)

    base = PdfReader("backend/pdf/vehicle_form.pdf")
    overlay = PdfReader(packet)

    writer = PdfWriter()
    page1 = base.pages[0]
    page1.merge_page(overlay.pages[0])
    writer.add_page(page1)

    # ---------- PAGE 2 ----------
    packet2 = io.BytesIO()
    c2 = canvas.Canvas(packet2, pagesize=A4)
    c2.setFont("Helvetica", 9)

    c2.drawString(280, 641, data.get("fee_paid", ""))
    c2.drawString(160, 545, data.get("date", ""))

    c2.save()
    packet2.seek(0)

    overlay2 = PdfReader(packet2)
    page2 = base.pages[1]
    page2.merge_page(overlay2.pages[0])
    writer.add_page(page2)

    # ---------- OUTPUT ----------
    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return output
