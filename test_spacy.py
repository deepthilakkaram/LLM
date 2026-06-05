import spacy

nlp = spacy.load("en_core_web_sm")

text = "Apple is planning to open a new office in Hyderabad"

doc = nlp(text)

for ent in doc.ents:
    print(ent.text, ent.label_)