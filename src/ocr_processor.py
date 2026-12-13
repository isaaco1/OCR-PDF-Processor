from pathlib import Path
import logging

from src.company_assigner import CompanyAssigner
from src.filename_generator import FilenameGenerator
from src.log_manager import LogManager
from src.utils.settings import INTERNAL_COMPANIES
from src.utils.json_handler import load_json, validate_json_structure

class OCRProcessor:
    def __init__(self, json_file_path):
        self.json_file_path = json_file_path
        self.data = None
        self.load_json()

    def load_json(self):
        self.data = load_json(self.json_file_path)
        if not validate_json_structure(self.data):
            self.data = None
            raise ValueError("Invalid OCR metadata: company_name, document_title and date must be non-empty strings (maximum 1024 characters each).")

    def extract_data(self):
        if self.data is None:
            logging.error("No data loaded. Please load a JSON file first.")
            return None
        
        # Extract relevant data from the JSON
        extracted_data = {
            "company_name": self.data.get("company_name"),
            "document_title": self.data.get("document_title"),
            "date": self.data.get("date"),
            "content": self.data.get("content")
        }
        return extracted_data

    def process(self):
        extracted_data = self.extract_data()
        if extracted_data:
            # Implement further processing logic here
            logging.info("OCR document metadata extracted successfully")
            return extracted_data
        return None


def _build_company_map():
    alias_map = {}
    for canonical, aliases in INTERNAL_COMPANIES.items():
        alias_map[canonical] = canonical
        for alias in aliases or []:
            alias_map[alias] = canonical
    return alias_map


def suggest_json_file(json_file_path):
    """Return a suggested filename and company without writing documents or logs."""
    path = Path(json_file_path)
    if not path.is_file():
        raise FileNotFoundError(f"JSON file not found: {path}")

    processor = OCRProcessor(path)
    extracted = processor.extract_data()
    if not extracted:
        raise ValueError("No extractable data found in JSON file.")

    assigner = CompanyAssigner(_build_company_map())
    resolved_company = assigner.resolve_company_name(extracted.get("company_name"))
    document_type = extracted.get("document_title") or extracted.get("document_type") or "Document"
    payload = {
        "company": resolved_company,
        "document_type": document_type,
        "date": extracted.get("date")
    }

    generator = FilenameGenerator()
    filename = generator.generate_filename(payload)

    return {"original_path": str(path), "filename": filename, "company": resolved_company}


def process_json_files(json_file_path):
    result = suggest_json_file(json_file_path)
    log_manager = LogManager()
    log_manager.log_entry(result["filename"], "success")
    logging.info("OCR file processed successfully")
    return result
