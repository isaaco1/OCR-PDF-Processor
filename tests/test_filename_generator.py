import unittest
from src.filename_generator import FilenameGenerator

class TestFilenameGenerator(unittest.TestCase):

    def setUp(self):
        self.generator = FilenameGenerator()

    def test_generate_filename_with_valid_data(self):
        json_data = {
            "company": "Example Corp",
            "date": "2023-10-01",
            "document_type": "Invoice"
        }
        expected_filename = "Example_Corp_Invoice_2023-10-01.json"
        generated_filename = self.generator.generate_filename(json_data)
        self.assertEqual(generated_filename, expected_filename)

    def test_generate_filename_with_missing_company(self):
        json_data = {
            "date": "2023-10-01",
            "document_type": "Invoice"
        }
        expected_filename = "Unknown_Invoice_2023-10-01.json"
        generated_filename = self.generator.generate_filename(json_data)
        self.assertEqual(generated_filename, expected_filename)

    def test_generate_filename_with_special_characters(self):
        json_data = {
            "company": "Example Corp & Co.",
            "date": "2023-10-01",
            "document_type": "Report"
        }
        expected_filename = "Example_Corp__Co._Report_2023-10-01.json"
        generated_filename = self.generator.generate_filename(json_data)
        self.assertEqual(generated_filename, expected_filename)

    def test_generate_filename_with_empty_data(self):
        json_data = {}
        expected_filename = "Unknown_Unknown.json"
        generated_filename = self.generator.generate_filename(json_data)
        self.assertEqual(generated_filename, expected_filename)

if __name__ == '__main__':
    unittest.main()