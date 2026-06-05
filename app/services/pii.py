
# provider = NlpEngineProvider(nlp_configuration=configuration)
# nlp_engine = provider.create_engine()

# analyzer = AnalyzerEngine(nlp_engine=nlp_engine)
# anonymizer = AnonymizerEngine()


# def redact_pii(text):
#     results = analyzer.analyze(text=text, language="en")

#     anonymized = anonymizer.anonymize(
#         text=text,
#         analyzer_results=results
#     )

#     return anonymized.text



# def redact_pii(text):
#     results = analyzer.analyze(text=text, language="en")

#     anonymized = anonymizer.anonymize(
#         text=text,
#         analyzer_results=results
#     )

#     return anonymized.text






from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider

configuration = {
    "nlp_engine_name": "spacy",
    "models": [
        {
            "lang_code": "en",
            "model_name": "en_core_web_sm"
        }
    ]
}

provider = NlpEngineProvider(nlp_configuration=configuration)
nlp_engine = provider.create_engine()

analyzer = AnalyzerEngine(nlp_engine=nlp_engine)
anonymizer = AnonymizerEngine()


def redact_pii(text):

    results = analyzer.analyze(
        text=text,
        language="en",
        entities=[
            "PHONE_NUMBER",
            "EMAIL_ADDRESS"
        ]
    )

    anonymized = anonymizer.anonymize(
        text=text,
        analyzer_results=results
    )

    return anonymized.text


# app/services/pii.py

import re

def redact_pii(text: str):

    text = re.sub(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", "[EMAIL]", text)
    text = re.sub(r"\b\d{10}\b", "[PHONE]", text)

    return text