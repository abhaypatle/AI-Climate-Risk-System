def farmer_assistant(question: str, language: str = "english") -> dict:
    q = question.lower()

    if "rain" in q or "barish" in q:
        answer = "Rainfall risk is possible. Avoid pesticide spraying before rain."
    elif "cotton" in q:
        answer = "For cotton, monitor soil moisture and avoid waterlogging."
    elif "heat" in q or "garmi" in q:
        answer = "During heatwave, irrigate early morning or evening."
    else:
        answer = "Monitor rainfall, temperature, soil moisture and crop stress regularly."

    return {
        "language": language,
        "answer": answer
    }
