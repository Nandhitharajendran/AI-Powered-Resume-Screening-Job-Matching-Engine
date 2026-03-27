import spacy

nlp = spacy.load("en_core_web_sm")


def extract_skills(text):

    doc = nlp(text.lower())

    skills = set()

    for token in doc:

        if token.pos_ in ["NOUN", "PROPN"] and len(token.text) > 2:

            skills.add(token.text)

    return list(skills)