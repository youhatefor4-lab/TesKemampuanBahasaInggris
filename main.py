import json

from parser import DocumentParser
from question_classifier import QuestionClassifier


REFERENCE_FILE = "data/teks_referensi.docx"
QUESTION_FILE = "data/soal.docx"


def main():

    parser = DocumentParser()

    reference_text = parser.read_docx(
        REFERENCE_FILE
    )

    question_text = parser.read_docx(
        QUESTION_FILE
    )

    classifier = QuestionClassifier()

    analysis = classifier.analyze_questions(
        question_text
    )

    summary = {}

    for item in analysis:

        category = item["category"]

        if category not in summary:
            summary[category] = 0

        summary[category] += 1

    report = {
        "reference_length": len(reference_text),
        "question_count": len(analysis),
        "category_summary": summary,
        "questions": analysis
    }

    with open(
        "sample_output.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            report,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("Analysis Finished")
    print(json.dumps(report, indent=4))


if __name__ == "__main__":
    main()
