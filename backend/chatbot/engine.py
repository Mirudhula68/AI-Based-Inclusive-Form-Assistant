# backend/chatbot/chatbot_engine.py

from backend.chatbot.pension_questions import get_pension_questions
from backend.chatbot.labour_questions import get_labour_questions
from backend.chatbot.fitness_questions import get_fitness_questions
from backend.chatbot.vehicle_questions import get_vehicle_questions
from backend.chatbot.sign_questions import get_sign_questions


class ChatbotEngine:
    def __init__(self):
        self.form = None
        self.questions = []
        self.index = 0
        self.answers = {}
        self.lang = "en"
        self.stage = "FORM_SELECTION"  # NEW

    # ---------------- LANGUAGE ----------------
    def set_language(self, lang):
        self.lang = lang

    # ---------------- FORM SELECTION ----------------
    def get_form_question(self):
        if self.lang == "en":
            return (
                "Select the form you want to fill:\n"
                "1. Pension Form\n"
                "2. Labour Form\n"
                "3. Fitness Certificate\n"
                "4. Sign Language Interpreter\n"
                "5. Vehicle Form"
            )
        else:
            return (
                "நீங்கள் நிரப்ப விரும்பும் படிவத்தை தேர்வு செய்யவும்:\n"
                "1. பென்ஷன் படிவம்\n"
                "2. தொழிலாளர் படிவம்\n"
                "3. உடற்தகுதி சான்றிதழ்\n"
                "4. சைகை மொழி மொழிபெயர்ப்பாளர்\n"
                "5. வாகன படிவம்"
            )

    def select_form(self, choice):
        if choice == "1":
            self.form = "pension"
            self.questions = get_pension_questions()
        elif choice == "2":
            self.form = "labour"
            self.questions = get_labour_questions()
        elif choice == "3":
            self.form = "fitness"
            self.questions = get_fitness_questions()
        elif choice == "4":
            self.form = "sign"
            self.questions = get_sign_questions()
        elif choice == "5":
            self.form = "vehicle"
            self.questions = get_vehicle_questions()  # add later
        else:
            return False

        self.stage = "QUESTIONNAIRE"
        self.index = 0
        self.answers = {}
        return True

    # ---------------- QUESTIONS ----------------
    def get_question(self):
        if self.stage == "FORM_SELECTION":
            return self.get_form_question()

        return self.questions[self.index][self.lang]

    def submit(self, value):
        if self.stage == "FORM_SELECTION":
            return self.select_form(value)

        key = self.questions[self.index]["key"]
        self.answers[key] = value
        self.index += 1

    def has_next(self):
        if self.stage == "FORM_SELECTION":
            return True
        return self.index < len(self.questions)

    def get_answers(self):
        return self.answers

    def get_selected_form(self):
        return self.form
