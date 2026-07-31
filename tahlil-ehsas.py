# projeh tahlil ehsas

positive_words = ["خوب", "عالی", "موفق", "خوشحال", "راحت"]
negative_words = ["بد", "ناراحت", "خسته", "استرس", "نگران"]

def analyze_emotion(text):
    pos = sum(word in text for word in positive_words)
    neg = sum(word in text for word in negative_words)

    if pos > neg:
        return "مثبت"
    elif neg > pos:
        return "منفی"
    else:
        return "خنثی"

texts = {
    "علی": "امتحان خوب بود",
    "سارا": "خیلی استرس داشتم",
    "مهدی": "امتحان معمولی بود",
    "نرگس": "امتحان عالی بود"
}

emotion_result = {
    name: analyze_emotion(text)
    for name, text in texts.items()
}

print(emotion_result)
