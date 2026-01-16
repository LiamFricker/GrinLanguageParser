
from grin.print import grinPrint
import unittest
import contextlib
import io

class TestGrinPrint(unittest.TestCase):

    def test_grinPrintInitializesEmpty(self) -> None:
        gP = grinPrint()
        with contextlib.redirect_stdout(io.StringIO()) as output:
            gP.printList()
        self.assertEqual(output.getvalue(), "")

    def test_grinPrintAddsProperly(self) -> None:
        gP = grinPrint()
        gP.add("Hey Hey Hey")
        with contextlib.redirect_stdout(io.StringIO()) as output:
            gP.printList()
        self.assertEqual(output.getvalue(), "Hey Hey Hey\n")

    def test_grinPrintMultipleProperly(self) -> None:
        gP = grinPrint()
        gP.add("Hey")
        gP.add("Hey")
        gP.add("Hey")
        with contextlib.redirect_stdout(io.StringIO()) as output:
            gP.printList()
        self.assertEqual(output.getvalue(), "Hey\nHey\nHey\n")

