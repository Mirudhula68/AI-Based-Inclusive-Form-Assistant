def get_fitness_questions():
    return [

        # ---------- BASIC DETAILS ----------
        {"key": "name", "en": "Name of the applicant"},
        {"key": "relation_name", "en": "Son / Wife / Daughter of"},
        {"key": "permanent_address", "en": "Permanent address"},
        {"key": "temporary_address", "en": "Temporary / Official address (if any)"},

        # ---------- DOB ----------
        {"key": "dob", "en": "Date of birth"},
        {"key": "age", "en": "Age on date of application"},

        # ---------- IDENTIFICATION ----------
        {"key": "id_mark1", "en": "Identification mark – I"},
        {"key": "id_mark2", "en": "Identification mark – II"},

        # ---------- DECLARATION ----------
        {"key": "epilepsy", "en": "Do you suffer from epilepsy or sudden loss of consciousness? (Yes/No)"},
        {"key": "vision", "en": "Are you able to distinguish with each eye? (Yes/No)"},
        {"key": "loss_of_limb", "en": "Have you lost either hand or foot? (Yes/No)"},
        {"key": "color_blindness", "en": "Can you distinguish red and green colours? (Yes/No)"},
        {"key": "night_blindness", "en": "Do you suffer from night blindness? (Yes/No)"},
        {"key": "deafness", "en": "Are you so deaf as to be unable to hear ordinary sound signal? (Yes/No)"},
        {"key": "other_disease", "en": "Any other disease likely to cause danger? (Yes/No)"}
    ]
