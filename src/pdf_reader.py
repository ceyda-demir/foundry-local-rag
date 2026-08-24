from pathlib import Path

from pypdf import PdfReader

from config import DOCUMENTS_FOLDER


class PDFReader:
    def __init__(self, documents_folder: str = DOCUMENTS_FOLDER) -> None:
        self.documents_folder = Path(documents_folder)

    def get_pdf_files(self) -> list[Path]:
        return list(self.documents_folder.glob("*.pdf"))

    def read_pdf(self, pdf_path: Path) -> str:
        reader = PdfReader(pdf_path)
        pages: list[str] = []

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                pages.append(page_text)

        return "\n".join(pages)

    def read_all_pdfs(self) -> list[dict]:
        pdf_files = self.get_pdf_files()

        if not pdf_files:
            raise FileNotFoundError(
                f"{self.documents_folder} klasöründe PDF bulunamadı."
            )

        documents = []

        for pdf_file in pdf_files:
            documents.append(
                {
                    "filename": pdf_file.name,
                    "text": self.read_pdf(pdf_file),
                }
            )

        return documents