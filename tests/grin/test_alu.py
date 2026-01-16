
from grin.alu import GrinOperationError, Addition, Subtraction, Multiplication, Division
import unittest

class TestGrinAlu(unittest.TestCase):

    def test_grinAdditionPassesWithTwoInts(self) -> None:
        A = Addition()
        A._failCondition(1, 1)
        self.assertEqual(True, True)

    def test_grinAdditionPassesWithTwoStrings(self) -> None:
        A = Addition()
        A._failCondition("1", "1")
        self.assertEqual(True, True)

    def test_grinAdditionFailsWithStringAndInts(self) -> None:
        A = Addition()
        with self.assertRaises(GrinOperationError) as GIE:
            A._failCondition("one", 1)
        self.assertEqual("Addition Error: Attempted to add a string to a number", str(GIE.exception))

    def test_grinAdditionFailsWithIntAndString(self) -> None:
        A = Addition()
        with self.assertRaises(GrinOperationError) as GIE:
            A._failCondition(1, "one")
        self.assertEqual("Addition Error: Attempted to add a number to a string", str(GIE.exception))

    def test_grinSubtractionPassesWithTwoInts(self) -> None:
        S = Subtraction()
        S._failCondition(1, 1)
        self.assertEqual(True, True)

    def test_grinSubtractionFailsWithString(self) -> None:
        S = Subtraction()
        with self.assertRaises(GrinOperationError) as GIE:
            S._failCondition("one", 1)
        with self.assertRaises(GrinOperationError) as GIE:
            S._failCondition(1, "one")
        with self.assertRaises(GrinOperationError) as GIE:
            S._failCondition("one", "1")
        self.assertEqual("Subtraction Error: Attempted to subtract a string", str(GIE.exception))

    def test_grinMultiplicationPassesWithTwoInts(self) -> None:
        M = Multiplication()
        M._failCondition(1, 1)
        self.assertEqual(True, True)

    def test_grinMultiplicationFailsWithTwoStrings(self) -> None:
        M = Multiplication()
        with self.assertRaises(GrinOperationError) as GIE:
            M._failCondition("1", "1")
        self.assertEqual("Multiplication Error: Attempted to multiply a string by a string", str(GIE.exception))

    def test_grinMultiplicationFailsWithStringAndFloats(self) -> None:
        M = Multiplication()
        with self.assertRaises(GrinOperationError) as GIE:
            M._failCondition("1", 1.5)
        self.assertEqual("Multiplication Error: Attempted to multiply a string by a float", str(GIE.exception))
        with self.assertRaises(GrinOperationError) as GIE:
            M._failCondition(1.5, "1")
        self.assertEqual("Multiplication Error: Attempted to multiply a float by a string", str(GIE.exception))

    def test_grinDivisionPassesWithTwoInts(self) -> None:
        D = Division()
        D._failCondition(1, 1)
        self.assertEqual(True, True)

    def test_grinDivisionFailsWithString(self) -> None:
        D = Division()
        with self.assertRaises(GrinOperationError) as GIE:
            D._failCondition("one", 1)
        with self.assertRaises(GrinOperationError) as GIE:
            D._failCondition(1, "one")
        with self.assertRaises(GrinOperationError) as GIE:
            D._failCondition("one", "1")
        self.assertEqual("Division Error: Attempted to divide a string", str(GIE.exception))

    def test_grinDivisionFailsDivideByZero(self) -> None:
        D = Division()
        with self.assertRaises(GrinOperationError) as GIE:
            D._failCondition(1, 0)
        self.assertEqual("Division Error: Attempted to divide by zero", str(GIE.exception))
