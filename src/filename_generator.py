import re
from datetime import datetime


class FilenameGenerator:
    _invalid_char_pattern = re.compile(r"[^A-Za-z0-9._-]")

    def generate_filename(self, json_data):
        company = (json_data.get('company') or json_data.get('company_name') or 'Unknown').strip()
        document_type = (json_data.get('document_type') or json_data.get('document_title') or 'Unknown').strip()
        date_candidate = self._format_date(json_data.get('date'))

        components = [self._sanitize_component(company), self._sanitize_component(document_type)]
        if date_candidate:
            components.append(self._sanitize_component(date_candidate))

        filename_body = '_'.join(filter(None, components)) or 'Unknown'
        filename = f"{filename_body}.json"
        self.validate_filename(filename)
        return filename

    def generate_filenames_from_json(self, json_rows):
        return [self.generate_filename(row) for row in json_rows]

    @staticmethod
    def validate_filename(filename):
        if len(filename) > 255:
            raise ValueError("Filename exceeds the maximum length of 255 characters.")
        return True

    @classmethod
    def _sanitize_component(cls, value):
        if not value:
            return ''
        cleaned = str(value).replace(' ', '_')
        cleaned = cls._invalid_char_pattern.sub('_', cleaned)
        cleaned = re.sub(r'_{3,}', '__', cleaned)
        return cleaned.strip('_')

    @staticmethod
    def _format_date(value):
        if not value:
            return None
        if isinstance(value, datetime):
            return value.strftime('%Y-%m-%d')
        if isinstance(value, str):
            try:
                return datetime.strptime(value, '%Y-%m-%d').strftime('%Y-%m-%d')
            except ValueError:
                return value
        return str(value)