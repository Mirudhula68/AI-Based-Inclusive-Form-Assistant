from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PyPDF2 import PdfReader, PdfWriter
import io
def parse_family_members(text): 
    members = [] 
    if not text: 
        return members 
    rows = text.split(";") 
    for r in rows: 
        parts = [p.strip() for p in r.split(",")] 
        if len(parts) == 4: 
            members.append({ "name": parts[0], "age": parts[1], "relationship": parts[2], "marital": parts[3] }) 
            return members
def fill_labour_pdf(data: dict):

    pdfmetrics.registerFont(
        TTFont("Tamil", "backend/fonts/NotoSansTamil-Regular.ttf")
    )

    packet = io.BytesIO()
    c = canvas.Canvas(packet)
    c.setFont("Tamil", 9)

    c.drawString(90, 631, data.get("district", ""))
    c.drawString(162, 620, data.get("registration_no", ""))

    c.drawString(360, 580, data.get("worker_name", ""))
    c.drawString(360, 570, data.get("sex", ""))
    c.drawString(360, 540, data.get("religion", ""))
    c.drawString(360, 530, data.get("caste", ""))
    c.drawString(360, 518, data.get("category", ""))

    c.drawString(400, 480, data.get("father_or_husband", ""))
    c.drawString(400, 465, data.get("dob", ""))

    c.drawString(360, 410, data.get("marital_status", ""))
    c.drawString(380, 400, data.get("permanent_address", ""))
    c.drawString(360, 390, data.get("present_address", ""))

    c.drawString(360, 380, data.get("employment_status", ""))
    c.drawString(360, 360, data.get("employer_details", ""))

    c.drawString(360, 325, data.get("nature_of_work", ""))
    c.drawString(360, 300, data.get("years_of_employment", ""))
    members_text = data.get("family_members", "") 
    members = parse_family_members(members_text) 
    y = 260 
    for i, m in enumerate(members): 
        c.drawString(120,250, str(i + 1)) 
        c.drawString(200,250, m["name"]) 
        c.drawString(280,250, m["age"]) 
        c.drawString(370,250, m["relationship"]) 
        c.drawString(460,250, m["marital"]) 
        y -= 20
    c.drawString(360, 230, data.get("spouse_employed", ""))
    c.drawString(360, 220, data.get("spouse_employment_details", ""))

    c.save()
    packet.seek(0)

    base = PdfReader("backend/pdf/labour_form.pdf")
    overlay = PdfReader(packet)

    writer = PdfWriter()
    page = base.pages[0]
    page.merge_page(overlay.pages[0])
    writer.add_page(page)

    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return output
