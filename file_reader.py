from pypdf import PdfReader
from pathlib import Path

def read_report_file(file_path:str)->str:
    """
      Reads a medical report and returns raw text.

      Supported:
      - PDF
      - TXT

      Parameters
      ----------
      file_path : str
          Path to report file

      Returns
      -------
      str
          Extracted raw text
      """
    path=Path(file_path)
    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )
    if path.suffix.lower() == ".txt":
        with open(path, "r", encoding="utf-8") as file:
            text = file.read()
        return text

    elif path.suffix.lower() == ".pdf":
        reader = PdfReader(file_path)
        text = ""
        for page_no, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += page_text
                text += "\n"
        return text

    else:
        raise ValueError(
            f"Unsupported file type: {path.suffix}"
        )
