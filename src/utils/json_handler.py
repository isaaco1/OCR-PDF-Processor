import json

MAX_JSON_BYTES = 10 * 1024 * 1024
MAX_METADATA_CHARS = 1024


def load_json(file_path):
    try:
        with open(file_path, 'rb') as file:
            raw = file.read(MAX_JSON_BYTES + 1)
        if len(raw) > MAX_JSON_BYTES:
            raise ValueError('JSON file exceeds the 10 MiB limit.')
        return json.loads(raw.decode('utf-8-sig'))
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ValueError('Unable to read or parse JSON input.') from exc


def validate_json_structure(data, required_fields=None):
    if not isinstance(data, dict):
        return False
    if required_fields is None:
        required_fields = ['company_name', 'document_title', 'date']
    for field in required_fields:
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            return False
        if len(value) > MAX_METADATA_CHARS:
            return False
    return True


def extract_fields(data, fields):
    return {field: data.get(field) for field in fields}
