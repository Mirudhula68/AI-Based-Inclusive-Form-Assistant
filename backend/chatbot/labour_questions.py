# backend/chatbot/labour_questions.py

def get_labour_questions():
    return [

        # -------- HEADER --------
        {"key": "district", "en": "District", "ta": "மாவட்டம்"},
        {"key": "registration_no", "en": "Registration Number (if any)", "ta": "பதிவு எண் (இருந்தால்)"},

        # -------- Q1 --------
        {"key": "worker_name", "en": "Name of the Worker", "ta": "தொழிலாளரின் பெயர்"},
        {"key": "sex", "en": "Sex (M / F / TG)", "ta": "பாலினம் (ஆண் / பெண் / மாற்றுப் பாலினம்)"},
        {"key": "religion", "en": "Religion", "ta": "மதம்"},
        {"key": "caste", "en": "Caste", "ta": "சாதி"},
        {"key": "category", "en": "Category (SC / ST / MBC / BC / OC)", "ta": "வகை (SC / ST / MBC / BC / OC)"},

        # -------- Q2 --------
        {"key": "father_or_husband", "en": "Name of Father / Husband", "ta": "தந்தை / கணவர் பெயர்"},

        # -------- Q3 --------
        {"key": "dob", "en": "Date of Birth (DD/MM/YYYY)", "ta": "பிறந்த தேதி (நாள்/மாதம்/ஆண்டு)"},

        # -------- Q4 --------
        {
            "key": "marital_status",
            "en": "Marital Status (Married / Unmarried / Widow / Widower)",
            "ta": "திருமண நிலை (திருமணமானவர் / திருமணமாகாதவர் / விதவை / விதவர்)"
        },

        # -------- Q5 --------
        {"key": "permanent_address", "en": "Permanent Address", "ta": "நிரந்தர முகவரி"},

        # -------- Q6 --------
        {"key": "present_address", "en": "Present Address", "ta": "தற்போதைய முகவரி"},

        # -------- Q7 --------
        {
            "key": "employment_status",
            "en": "Self-employed or Employed?",
            "ta": "சுயதொழிலாளரா அல்லது வேலைவாய்ப்பில் உள்ளவரா?"
        },

        # -------- Q8 --------
        {
            "key": "employer_details",
            "en": "If employed, name and address of establishment / employer / contractor",
            "ta": "வேலைவாய்ப்பில் இருந்தால், நிறுவனத்தின் பெயர் மற்றும் முகவரி"
        },

        # -------- Q9 --------
        {"key": "nature_of_work", "en": "Nature of Work", "ta": "வேலையின் தன்மை"},

        # -------- Q10 --------
        {
            "key": "years_of_employment",
            "en": "Number of years engaged in employment",
            "ta": "வேலை செய்த ஆண்டுகளின் எண்ணிக்கை"
        },

        # -------- Q11 (TABLE) --------
        {
            "key": "family_members",
            "en": "Family Members (Name, Age, Relationship, Marital Status)",
            "ta": "குடும்ப உறுப்பினர்கள் (பெயர், வயது, உறவு, திருமண நிலை)"
        },

        # -------- Q12 --------
        {
            "key": "spouse_employed",
            "en": "Is wife / husband employed? (Yes / No)",
            "ta": "மனைவி / கணவர் வேலைவாய்ப்பில் உள்ளாரா? (ஆம் / இல்லை)"
        },
        {
            "key": "spouse_employment_details",
            "en": "If yes, furnish details",
            "ta": "ஆம் என்றால் விவரங்களை வழங்கவும்"
        }
    ]
