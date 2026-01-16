
from grin.token import GrinTokenCategory, GrinTokenKind, GrinToken

class GrinLineError(Exception):
    """Raised when a line is invalid."""
    def __init__(self, message):
        formatted = f'{message}'
        super().__init__(formatted)

class GOTO:
    def __init__(self, target, lines):
        """
            Target is a GrinToken
            Lines is a list of a list of GrinTokens
        """
        self._target = target
        self._lines = lines

    def getLine(self):
        """
            Gets the line from the specified target. If the target is valid
            The line is then returned. Raises an error is the destination is
            invalid.
        """
        if self._target.kind().category() == GrinTokenCategory.LITERAL_VALUE:
            lineValue = self._target.value()
            self._isLineValid(lineValue)
            return lineValue
        else:
            for line in self._lines:
                if line[1] is GrinToken and line[1].kind() == GrinTokenKind.COLON and line[
                    0].value() == self._target:
                    return line[0].location().line()
            raise(GrinLineError("Line Error: GOTO Destination not Found!"))


    def _isLineValid(self, lineValue):
        """Helper method in getLine that checks if the line is valid
           Raises an exception if not.
        """
        if lineValue > len(self._lines) or lineValue <= 0:
            raise(GrinLineError("Line Error: GOTO Jump line out of bounds"))

class GOTO_IF(GOTO):
    """Subclass of Goto with the isIfValid method"""
    def __init__(self, target, lines, value1, op, value2, **kw):
        """
            Value1 is the first value in the if statement
            Value2 is the second value in the if statement
            op is an GrinToken.GrinTokenKind.index() for an operation
        """
        super().__init__(target=target, lines=lines, **kw)
        self._value1 = value1
        self._op = op
        self._value2 = value2


    def isIfValid(self) -> bool:
        """
        Returns if the operation was successful
        """

        match self._op:
            case 6:
                return self._value1 == self._value2
            case 9:
                return self._value1 > self._value2
            case 10:
                return self._value1 >= self._value2
            case 15:
                return self._value1 < self._value2
            case 16:
                return self._value1 <= self._value2
            case 22:
                return self._value1 != self._value2
        return False

class GOSUB(GOTO):
    """
        Subclass of Goto
        Stores a return value that can be returned
    """
    def __init__(self, target, lines, returnValue, **kw):
        """Takes a returnValue where return value is the current line"""
        super().__init__(target=target, lines=lines, **kw)
        self._returnValue = returnValue

    def returnValue(self) -> int:
        """Returns the return value"""
        return self._returnValue

class GOSUB_IF(GOSUB, GOTO_IF):
    """Subclass of both Gosub and Goto_IF"""
    def __init__(self, target, lines, returnValue, value1, op, value2):
        super().__init__(target=target, lines = lines, returnValue = returnValue, value1=value1, op=op, value2=value2)
