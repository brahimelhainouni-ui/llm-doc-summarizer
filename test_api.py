import unittest
from unittest.mock import Mock

from main import clean_adoc_text, summarize


class SummaryTests(unittest.TestCase):
    def test_empty_document(self):
        client = Mock()
        with self.assertRaisesRegex(ValueError, "no text"):
            summarize(clean_adoc_text("=  \n\n"), client)
        client.responses.create.assert_not_called()

    def test_summary_from_cleaned_document(self):
        client = Mock()
        client.responses.create.return_value.output_text = "Revenue increased."
        document = clean_adoc_text("= Report\n\nRevenue increased by 5%.")
        self.assertEqual(summarize(document, client), "Revenue increased.")
        client.responses.create.assert_called_once()
        prompt = client.responses.create.call_args.kwargs["input"]
        self.assertIn("Report\nRevenue increased by 5%.", prompt)
        self.assertNotIn("= Report", prompt)


if __name__ == "__main__":
    unittest.main()
