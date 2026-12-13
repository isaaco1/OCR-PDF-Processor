import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.ocr_processor import OCRProcessor, process_json_files
from src.utils.json_handler import load_json, validate_json_structure


class TestSecurity(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'input.json'
        self.data = dict(company_name='Company A', document_title='Invoice',
                         date='2026-01-01', content='PRIVATE_TEST_MARKER')

    def write(self, data):
        self.path.write_text(json.dumps(data), encoding='utf-8')

    def test_sensitive_content_not_logged(self):
        self.write(self.data)
        with self.assertLogs(level='INFO') as captured:
            result = OCRProcessor(self.path).process()
        self.assertEqual(result['content'], 'PRIVATE_TEST_MARKER')
        self.assertNotIn('PRIVATE_TEST_MARKER', '\n'.join(captured.output))
        self.assertNotIn('Company A', '\n'.join(captured.output))

    def test_reject_non_objects_and_bad_metadata(self):
        for data in ([], {}, dict(self.data, company_name=[]),
                     dict(self.data, document_title=' '), dict(self.data, date=123),
                     dict(self.data, company_name='x' * 1025)):
            with self.subTest(data_type=type(data)):
                self.write(data)
                self.assertFalse(validate_json_structure(data))
                with self.assertRaises(ValueError):
                    OCRProcessor(self.path)

    def test_size_limit(self):
        self.write(self.data)
        with patch('src.utils.json_handler.MAX_JSON_BYTES', 8):
            with self.assertRaisesRegex(ValueError, 'limit'):
                load_json(self.path)

    def test_utf8_bom(self):
        self.path.write_text(json.dumps(self.data), encoding='utf-8-sig')
        self.assertEqual(load_json(self.path), self.data)

    def test_local_log_created_without_document_content(self):
        self.write(self.data)
        old_cwd = Path.cwd()
        try:
            os.chdir(self.temp.name)
            with self.assertLogs(level='INFO') as captured:
                result = process_json_files(self.path)
            self.assertEqual(result['filename'], 'Company_A_Invoice_2026-01-01.json')
            audit_log = Path('logs/processed_files.csv').read_text()
            self.assertIn(result['filename'], audit_log)
            self.assertNotIn('PRIVATE_TEST_MARKER', audit_log)
            self.assertNotIn(str(self.path), '\n'.join(captured.output))
        finally:
            os.chdir(old_cwd)


if __name__ == '__main__':
    unittest.main()
