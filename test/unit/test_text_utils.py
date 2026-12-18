import unittest

from src.logic.text_utils import decode_html_text


class TestTextUtils(unittest.TestCase):
    def test_decode_html_text_with_entities_returns_plain_text(self) -> None:
        # Arrange
        raw_text = "&quot;Hi&quot; &amp; bye"

        # Act
        decoded_text = decode_html_text(raw_text)

        # Assert
        self.assertEqual(decoded_text, '"Hi" & bye')
