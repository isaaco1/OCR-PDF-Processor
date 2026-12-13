"""Read-only OCR metadata suggestions; no document or audit-log writes."""
import argparse
import json
import sys

from src.ocr_processor import suggest_json_file


def main(argv=None):
    parser = argparse.ArgumentParser(description="Suggest a JSON filename and company.")
    parser.add_argument("input", help="Path to one existing OCR-generated JSON file")
    args = parser.parse_args(argv)
    try:
        result = suggest_json_file(args.input)
    except (OSError, ValueError):
        print(json.dumps({"error": "Unable to process OCR JSON; check file availability, UTF-8 encoding, size and required metadata."}), file=sys.stderr)
        return 1
    print(json.dumps({
        "company": result["company"],
        "suggested_filename": result["filename"],
        "company_matched": result["company"] != "Unknown Company",
        "requires_review": True,
    }, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
