def load_json(file_path):
    import json
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        raise ValueError(f"Error loading JSON file: {exc}") from exc


def validate_json_structure(data, required_fields=None):
    if not isinstance(data, dict):
        return False
    if required_fields is None:
        required_fields = ["company_name", "document_title", "date"]
    return all(field in data for field in required_fields)


def extract_fields(data, fields):
    return {field: data.get(field) for field in fields}