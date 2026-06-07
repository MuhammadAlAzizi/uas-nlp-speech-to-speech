from langdetect import detect


def normalize_text(text):

    replacements = {
        "aku": "saya",
        "gak": "tidak",
        "bisa": "dapat",
        "book": "booking",
        "flight": "penerbangan"
    }

    normalized = text.lower()

    for k, v in replacements.items():
        normalized = normalized.replace(k, v)

    return normalized


# Simple language tagging

def language_tagging(text):

    words = text.split()

    tagged_words = []

    arabic_words = [
        "akhi",
        "uridu",
        "ila",
        "ghadan"
    ]

    english_words = [
        "flight",
        "schedule",
        "transport",
        "translate",
        "booking"
    ]

    for word in words:

        clean_word = word.lower().strip(",.?")

        if clean_word in english_words:
            tagged_words.append(f"{word}(EN)")

        elif clean_word in arabic_words:
            tagged_words.append(f"{word}(AR)")

        else:
            tagged_words.append(f"{word}(ID)")

    return " ".join(tagged_words)