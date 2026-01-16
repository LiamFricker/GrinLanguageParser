
import grin.input as gInput
from grin.input import GrinInputError
import unittest
from unittest.mock import patch


class TestGrinInput(unittest.TestCase):

    @patch('grin.input.input', return_value="5")
    def test_grinNumInputRunsCorrectly(self, mocked_input) -> None:
        self.assertEqual(gInput.grinNumInput(), 5)

    @patch('grin.input.input', return_value = "-5")
    def test_grinNumInputHandlesNegative(self, mocked_input) -> None:
        self.assertEqual(gInput.grinNumInput(), -5)

    @patch('grin.input.input', return_value = "5.5")
    def test_grinNumInputHandlesFloating(self, mocked_input) -> None:
        self.assertEqual(gInput.grinNumInput(), 5.5)

    @patch('grin.input.input', return_value = 'five')
    def test_grinNumStrRunsCorrectly(self, mocked_input) -> None:
        self.assertEqual(gInput.grinStrInput(), "five")

    @patch('grin.input.input', return_value = 'five')
    def test_grinNumInputThrowsErrorOnStringInput(self, mocked_input) -> None:
        with self.assertRaises(GrinInputError) as GIE:
            gInput.grinNumInput()