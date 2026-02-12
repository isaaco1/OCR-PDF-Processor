import unittest
from pathlib import Path

from src.utils.json_handler import load_json, validate_json_structure


class TestJsonHandler(unittest.TestCase):

    def setUp(self):
        sample_dir = Path('data') / 'sample_inputs'
        self.valid_json_path = sample_dir / 'valid_sample.json'
        self.invalid_json_path = sample_dir / 'invalid_json.json'
        self.invalid_structure_path = sample_dir / 'invalid_structure.json'

    def test_load_json_valid(self):
        data = load_json(self.valid_json_path)
        self.assertIsInstance(data, dict)

    def test_load_json_invalid(self):
        with self.assertRaises(ValueError):
            load_json(self.invalid_json_path)

    def test_validate_json_structure_valid(self):
        data = load_json(self.valid_json_path)
        self.assertTrue(validate_json_structure(data))

    def test_validate_json_structure_invalid(self):
        data = load_json(self.invalid_structure_path)
        self.assertFalse(validate_json_structure(data))


if __name__ == '__main__':
    unittest.main()