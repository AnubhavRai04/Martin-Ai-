from pathlib import Path

from pypdf import PdfReader
from docx import Document


class FileReader:
    ALLOWED_EXTENSIONS = {
        ".txt",
        ".py",
        ".json",
        ".md",
        ".csv",
        ".log",
        ".pdf",
        ".docx"
    }

    def read(self, file_path):
        path = Path(file_path)

        if not path.exists():
            return {
                "success": False,
                "error": "File does not exist."
            }

        if not path.is_file():
            return {
                "success": False,
                "error": "The provided path is not a file."
            }

        extension = path.suffix.lower()

        if extension not in self.ALLOWED_EXTENSIONS:
            return {
                "success": False,
                "error": f"Unsupported file type: {extension}"
            }

        try:
            if extension == ".pdf":
                content = self._read_pdf(path)

            elif extension == ".docx":
                content = self._read_docx(path)

            else:
                content = path.read_text(
                    encoding="utf-8"
                )

            if not content.strip():
                return {
                    "success": False,
                    "error": (
                        "No readable text was found "
                        "inside the file."
                    )
                }

            return {
                "success": True,
                "name": path.name,
                "path": str(path.resolve()),
                "extension": extension,
                "content": content
            }

        except PermissionError:
            return {
                "success": False,
                "error": (
                    "Martin does not have permission "
                    "to read this file."
                )
            }

        except Exception as error:
            return {
                "success": False,
                "error": str(error)
            }

    def _read_pdf(self, path):
        reader = PdfReader(str(path))

        pages = []

        for page_number, page in enumerate(
            reader.pages,
            start=1
        ):
            text = page.extract_text() or ""

            pages.append(
                f"\n--- Page {page_number} ---\n"
                f"{text}"
            )

        return "\n".join(pages)

    def _read_docx(self, path):
        document = Document(str(path))

        paragraphs = []

        for paragraph in document.paragraphs:
            text = paragraph.text.strip()

            if text:
                paragraphs.append(text)

        return "\n".join(paragraphs)