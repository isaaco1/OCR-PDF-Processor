# settings.py

INTERNAL_COMPANIES = {
    "Company A": ["Alias A1", "Alias A2"],
    "Company B": ["Alias B1", "Alias B2"],
    "Company C": ["Alias C1", "Alias C2"],
}

DEFAULT_OUTPUT_DIRECTORY = "output"
LOGGING_LEVEL = "INFO"
SUPPORTED_FILE_TYPES = [".json", ".pdf"]


def load_settings():
    return {
        "internal_companies": INTERNAL_COMPANIES,
        "default_output_directory": DEFAULT_OUTPUT_DIRECTORY,
        "logging_level": LOGGING_LEVEL,
        "supported_file_types": SUPPORTED_FILE_TYPES,
    }