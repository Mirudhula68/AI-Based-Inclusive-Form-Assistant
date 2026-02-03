def get_pension_questions():
    return [

        # -------- PAGE 1 --------
        {"key": "name", "en": "Name of the Government Employee (IN CAPITAL LETTERS)", "ta": "அரசு பணியாளரின் பெயர் (பெரிய எழுத்துகளில்)"},
        {"key": "father_name", "en": "Father’s / Husband’s Name", "ta": "தந்தை / கணவர் பெயர்"},
        {"key": "designation", "en": "Designation", "ta": "பதவி"},
        {"key": "grade", "en": "Selection / Special Grade (Yes / No)", "ta": "தேர்வு / சிறப்பு நிலை (ஆம் / இல்லை)"},
        {"key": "religion", "en": "Religion", "ta": "மதம்"},
        {"key": "ppo", "en": "PPO Number", "ta": "PPO எண்"},
        {"key": "gpf", "en": "GPF Number with Departmental Suffix", "ta": "GPF எண் (துறை குறியீடு உடன்)"},
        {"key": "dob", "en": "Date of Birth", "ta": "பிறந்த தேதி"},
        {"key": "doj", "en": "Date of Joining", "ta": "பணியில் சேர்ந்த தேதி"},
        {"key": "dor", "en": "Date of Retirement", "ta": "ஓய்வு பெற்ற தேதி"},
        {"key": "present_address", "en": "Present Residential Address with PIN", "ta": "தற்போதைய முகவரி (PIN உடன்)"},
        {"key": "mobile", "en": "Mobile Number", "ta": "மொபைல் எண்"},
        {"key": "retirement_address", "en": "Address after Retirement", "ta": "ஓய்வுக்குப் பிறகு முகவரி"},
        {"key": "payment_place", "en": "Place of Pension Payment", "ta": "பென்ஷன் பெறும் இடம்"},
        {"key": "commuted", "en": "Is pension commuted? (Yes/No)", "ta": "பென்ஷன் மாற்றம் செய்யப்படுகிறதா?"},
        {"key": "fraction", "en": "Fraction to be commuted", "ta": "மாற்றப்படும் பகுதி"},

        # -------- PAGE 2 --------
        {"key": "military_pension", "en": "Are you in receipt of Military Pension? (Yes / No)", "ta": "ராணுவ பென்ஷன் பெறுகிறீர்களா? (ஆம் / இல்லை)"},

        # Q15
        {"key": "military_ppo", "en": "If Yes, P.P.O. No.", "ta": "ஆம் என்றால், P.P.O. எண் "},

        {"key": "military_treasury", "en": "Treasury from which it is drawn","ta": "பணம் பெறும் கோஷாதாரம்"},
        {"key": "military_family_option", "en": "If in receipt of Military Pension, option exercised (Military / Civil Family Pension)", "ta": "ராணுவ பென்ஷன் இருந்தால் தேர்ந்தெடுத்த குடும்ப பென்ஷன் வகை"},

        {"key": "family_pensioner", "en": "Name of the Family Pensioner", "ta": "குடும்ப பென்ஷன் பெறுநரின் பெயர்"},
        {"key": "relationship", "en": "Relationship with Government Servant", "ta": "அரசு பணியாளருடன் உறவு"},
        {"key": "marital_status", "en": "Marital status of him or her", "ta": "திருமணமானவரா"},
        {"key": "family_dob", "en": "Date of Birth of Family Pensioner", "ta": "குடும்ப பென்ஷன் பெறுநரின் பிறந்த தேதி"},
        {"key": "handicapped", "en": "Physically Handicapped? (Yes/No)", "ta": "உடல் ஊனமுற்றவரா?"},
        {"key": "guardian", "en": "Name of Guardian in case of mentally retarded children", "ta": "மனநலம் பாதிக்கப்பட்ட குழந்தைகளின் பாதுகாவலரின் பெயர்"}

    ]
