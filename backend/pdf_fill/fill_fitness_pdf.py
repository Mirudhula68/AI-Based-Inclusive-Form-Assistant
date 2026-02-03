from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from PyPDF2 import PdfReader, PdfWriter
import io

def tick_yes_no(can, answer, yes_xy, no_xy):
    can.setFont("Helvetica", 12)
    if answer.lower() == "yes":
        can.drawString(*yes_xy, "✔")
    elif answer.lower() == "no":
        can.drawString(*no_xy, "✔")
    can.setFont("Helvetica", 9)

def fill_fitness_pdf(data: dict):
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("Helvetica", 9)

    can.drawString(320,670, data.get("name", ""))
    can.drawString(320,650, data.get("relation_name", ""))
    can.drawString(320,630, data.get("permanent_address", ""))
    can.drawString(320,555, data.get("temporary_address", ""))
    can.drawString(320,480, data.get("dob", ""))
    can.drawString(360,480, data.get("age", ""))
    can.drawString(320,440, data.get("id_mark1", "")) 
    can.drawString(320,410, data.get("id_mark2", ""))

    tick_yes_no(can, data.get("epilepsy",""), (520,350),(550,350))
    tick_yes_no(can, data.get("vision",""), (520,290),(550,290))
    tick_yes_no(can, data.get("loss_of_limb",""), (520,260),(550,260))
    tick_yes_no(can, data.get("color_blindness",""), (520,240),(550,240))
    tick_yes_no(can, data.get("night_blindness",""), (520,230),(550,230))
    tick_yes_no(can, data.get("deafness",""), (520,200),(550,200))
    tick_yes_no(can, data.get("other_disease",""), (520,175),(550,175))

    can.save()
    packet.seek(0)

    base = PdfReader("backend/pdf/fitness_form.pdf")
    overlay = PdfReader(packet)

    writer = PdfWriter()
    page = base.pages[0]
    page.merge_page(overlay.pages[0])
    writer.add_page(page)

    output = io.BytesIO()
    writer.write(output)
    output.seek(0)
    return output
