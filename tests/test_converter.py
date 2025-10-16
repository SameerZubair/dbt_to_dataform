import os
import shutil
import unittest
from src.converter import convert_dbt_to_dataform

class TestConverter(unittest.TestCase):

    def setUp(self):
        self.dbt_project_path = "tests/sample_dbt_project"
        self.dataform_project_path = "tests/sample_dataform_project"
        os.makedirs(self.dataform_project_path, exist_ok=True)

    def tearDown(self):
        shutil.rmtree(self.dataform_project_path)

    def test_convert_dbt_to_dataform(self):
        convert_dbt_to_dataform(self.dbt_project_path, self.dataform_project_path)

        # Check if the output file was created
        expected_output_path = os.path.join(self.dataform_project_path, "definitions/example.sqlx")
        self.assertTrue(os.path.exists(expected_output_path))

        # Check the content of the output file
        with open(expected_output_path, "r") as f:
            content = f.read()
            expected_content = """config { type: "view" }

-- models/example.sql
SELECT 1 AS id, 'test' AS name
"""
            self.assertEqual(content.strip(), expected_content.strip())

    def test_convert_dbt_with_refs_to_dataform(self):
        convert_dbt_to_dataform(self.dbt_project_path, self.dataform_project_path)

        # Check if the output file was created
        expected_output_path = os.path.join(self.dataform_project_path, "definitions/example_with_refs.sqlx")
        self.assertTrue(os.path.exists(expected_output_path))

        # Check the content of the output file
        with open(expected_output_path, "r") as f:
            content = f.read()
            expected_content = """config { type: "view" }

-- models/example_with_refs.sql
SELECT * FROM ${ref("example")}
UNION ALL
SELECT * FROM ${source("my_source", "my_table")}
"""
            self.assertEqual(content.strip(), expected_content.strip())

        # Check if the sources file was created
        expected_sources_path = os.path.join(self.dataform_project_path, "definitions/sources.js")
        self.assertTrue(os.path.exists(expected_sources_path))

        # Check the content of the sources file
        with open(expected_sources_path, "r") as f:
            content = f.read()
            expected_content = 'const my_source_my_table = source("my_source", "my_table");'
            self.assertEqual(content.strip(), expected_content.strip())


if __name__ == '__main__':
    unittest.main()