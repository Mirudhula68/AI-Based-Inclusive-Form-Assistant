from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from backend.chatbot.engine import ChatbotEngine
from backend.pdf_fill.fill_labour_pdf import fill_labour_pdf
from backend.pdf_fill.fill_pension_pdf import fill_pension_pdf
from backend.pdf_fill.fill_fitness_pdf import fill_fitness_pdf
from backend.pdf_fill.fill_sign_pdf import fill_sign_pdf
from backend.pdf_fill.fill_vehicle_pdf import fill_vehicle_pdf

app = FastAPI()
bot = ChatbotEngine()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/language/{lang}")
def set_language(lang: str):
    bot.set_language(lang)
    return {"question": bot.get_question()}

@app.post("/answer")
def answer(value: str):
    bot.submit(value)
    if bot.has_next():
        return {"question": bot.get_question()}
    return {"done": True}

from fastapi.responses import StreamingResponse

@app.get("/finish")
def finish():
    form = bot.get_selected_form()
    answers = bot.get_answers()

    if form == "pension":
        pdf_stream = fill_pension_pdf(answers)
        filename = "Pension_Form.pdf"

    elif form == "labour":
        pdf_stream = fill_labour_pdf(answers)
        filename = "Labour_Form.pdf"

    elif form == "fitness":
        pdf_stream = fill_fitness_pdf(answers)
        filename = "Fitness_Form.pdf"

    elif form == "sign":
        pdf_stream = fill_sign_pdf(answers)
        filename = "Sign_Interpreter_Form.pdf"

    elif form == "vehicle":
        pdf_stream = fill_vehicle_pdf(answers)
        filename = "Vehicle_Form.pdf"

    else:
        return {"error": "Form not implemented yet"}

    response = StreamingResponse(
        pdf_stream,
        media_type="application/pdf"
    )
    response.headers["Content-Disposition"] = f'attachment; filename="{filename}"'

    bot.__init__()  # reset chatbot
    return response



