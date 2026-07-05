from pathlib import Path

from pypdf import PdfReader
from docx import Document


class ResumeReader:
    """
    Reads resume files and returns plain text.
    Supports:
    - PDF
    - DOCX
    - TXT
    """

    @staticmethod
    def read(file):

        extension = Path(file.name).suffix.lower()

        if extension == ".pdf":
            return ResumeReader._read_pdf(file)

        elif extension == ".docx":
            return ResumeReader._read_docx(file)

        elif extension == ".txt":
            return ResumeReader._read_txt(file)

        else:
            raise ValueError("Unsupported file type.")

    @staticmethod
    def _read_pdf(file):

        reader = PdfReader(file)

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    @staticmethod
    def _read_docx(file):

        document = Document(file)

        text = ""

        for paragraph in document.paragraphs:

            text += paragraph.text + "\n"

        return text

    @staticmethod
    def _read_txt(file):

        return file.read().decode("utf-8")