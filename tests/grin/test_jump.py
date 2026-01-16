from grin.token import GrinTokenCategory, GrinTokenKind, GrinToken
from grin.jump import GrinLineError, GOTO, GOTO_IF, GOSUB, GOSUB_IF
from grin.location import GrinLocation

import unittest


class TestGrinMemory(unittest.TestCase):

    def test_grinReturnsCorrectLine(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup", location = GrinLocation(i+1,1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup", location = GrinLocation(i+1,2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(i+1,3), value = 5))
            lines.append(line)
        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(1,1), value = 5)
        GT = GOTO(target, lines)
        self.assertEqual(GT.getLine(), 5)

    def test_grinRaisesErrorOnOutOfBoundsLine(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup", location = GrinLocation(i+1,1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup", location = GrinLocation(i+1,2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(i+1,3), value = 5))
            lines.append(line)
        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(1,1), value = 15)
        GT = GOTO(target, lines)
        with self.assertRaises(GrinLineError) as GLE:
            GT.getLine()
        self.assertEqual("Line Error: GOTO Jump line out of bounds", str(GLE.exception))

    def test_grinRaisesErrorOnZeroLine(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup",
                                  location = GrinLocation(i + 1, 1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup",
                                  location = GrinLocation(i + 1, 2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup",
                                  location = GrinLocation(i + 1, 3), value = 5))
            lines.append(line)

        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup",
                           location = GrinLocation(1, 1), value = 0)
        GT = GOTO(target, lines)
        with self.assertRaises(GrinLineError) as GLE:
            GT.getLine()
        self.assertEqual("Line Error: GOTO Jump line out of bounds", str(GLE.exception))

    def test_grinRaisesErrorOnNegativeLine(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup",
                                  location = GrinLocation(i + 1, 1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup",
                                  location = GrinLocation(i + 1, 2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup",
                                  location = GrinLocation(i + 1, 3), value = 5))
            lines.append(line)

        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup",
                           location = GrinLocation(1, 1), value = -5)
        GT = GOTO(target, lines)
        with self.assertRaises(GrinLineError) as GLE:
            GT.getLine()
        self.assertEqual("Line Error: GOTO Jump line out of bounds", str(GLE.exception))

    def test_isIfValidReturnsTrue(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup", location = GrinLocation(i+1,1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup", location = GrinLocation(i+1,2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(i+1,3), value = 5))
            lines.append(line)
        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(1,1), value = 5)
        GT = GOTO_IF(target, lines, 1, 6, 1)
        self.assertEqual(GT.isIfValid(), True)
        GT = GOTO_IF(target, lines, 2, 9, 1)
        self.assertEqual(GT.isIfValid(), True)
        GT = GOTO_IF(target, lines, 1, 10, 1)
        self.assertEqual(GT.isIfValid(), True)
        GT = GOTO_IF(target, lines, 1, 15, 2)
        self.assertEqual(GT.isIfValid(), True)
        GT = GOTO_IF(target, lines, 1, 16, 1)
        self.assertEqual(GT.isIfValid(), True)
        GT = GOTO_IF(target, lines, 1, 22, 2)
        self.assertEqual(GT.isIfValid(), True)

    def test_isIfValidReturnsFalse(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup", location = GrinLocation(i+1,1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup", location = GrinLocation(i+1,2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(i+1,3), value = 5))
            lines.append(line)
        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(1,1), value = 5)
        GT = GOTO_IF(target, lines, 2, 6, 1)
        self.assertEqual(GT.isIfValid(), False)
        GT = GOTO_IF(target, lines, 1, 9, 1)
        self.assertEqual(GT.isIfValid(), False)
        GT = GOTO_IF(target, lines, 1, 10, 2)
        self.assertEqual(GT.isIfValid(), False)
        GT = GOTO_IF(target, lines, 2, 15, 2)
        self.assertEqual(GT.isIfValid(), False)
        GT = GOTO_IF(target, lines, 2, 16, 1)
        self.assertEqual(GT.isIfValid(), False)
        GT = GOTO_IF(target, lines, 2, 22, 2)
        self.assertEqual(GT.isIfValid(), False)

    def test_returnValueReturnsValue(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup",
                                  location = GrinLocation(i + 1, 1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup",
                                  location = GrinLocation(i + 1, 2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup",
                                  location = GrinLocation(i + 1, 3), value = 5))
            lines.append(line)
        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup",
                           location = GrinLocation(1, 1), value = 5)
        GS = GOSUB(target, lines, 5)
        self.assertEqual(GS.returnValue(), 5)

    def test_GOSUB_IF_ReturnsCorrectLine(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup", location = GrinLocation(i+1,1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup", location = GrinLocation(i+1,2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(i+1,3), value = 5))
            lines.append(line)
        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(1,1), value = 5)
        GT = GOSUB_IF(target, lines, 5, 1, 2, 1)
        self.assertEqual(GT.getLine(), 5)

    def test_GOSUB_IF_isIfValidReturnsTrue(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup", location = GrinLocation(i+1,1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup", location = GrinLocation(i+1,2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(i+1,3), value = 5))
            lines.append(line)
        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup", location = GrinLocation(1,1), value = 5)
        GS = GOSUB_IF(target, lines, 5, 1, 6, 1)
        self.assertEqual(GS.isIfValid(), True)

    def test_GOSUB_IF_returnValueReturnsValue(self) -> None:
        lines = []
        for i in range(5):
            line = []
            line.append(GrinToken(kind = GrinTokenKind.IDENTIFIER, text = "sup",
                                  location = GrinLocation(i + 1, 1), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.COLON, text = "sup",
                                  location = GrinLocation(i + 1, 2), value = 5))
            line.append(GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup",
                                  location = GrinLocation(i + 1, 3), value = 5))
            lines.append(line)
        target = GrinToken(kind = GrinTokenKind.LITERAL_INTEGER, text = "sup",
                           location = GrinLocation(1, 1), value = 5)
        GS = GOSUB_IF(target, lines, 5,1, 2, 1)
        self.assertEqual(GS.returnValue(), 5)