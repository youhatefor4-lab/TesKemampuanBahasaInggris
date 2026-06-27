from docx import Document


class DocumentParser:

    @staticmethod
    def read_docx(filepath):
        doc = Document(filepath)

        text = []

        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text.append(paragraph.text)

        return "\n".join(text)

    @staticmethod
    def read_txt(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()