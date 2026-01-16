"""
    This module serves to handle all the operations
    used in Grin
"""

from grin.memory import MemoryUnit

class GrinOperationError(Exception):
    """Raised when an error is encountered during numerical operations."""

    def __init__(self, message):
        formatted = f'{message}'
        super().__init__(formatted)

class BaseOperation:
    """This is an abstract class intended to only be used to build the operation classes"""

    def opVar(self, varName, varValue, mem: MemoryUnit, valueIsVariable = False):
        """This checks and assigns the values if they are valid then
        checks for errors before returning the values"""
        value2 = mem.getValueOrVariable(varValue, valueIsVariable)
        value1 = mem.getVar(varName)
        self._failCondition(value1, value2)
        return value2, value1

    def _failCondition(self, value1, value2):
        """This is empty since there is no fail condition"""
        pass

class Addition(BaseOperation):
    """This class represents the addition operation"""
    def opVar(self, varName, varValue, mem: MemoryUnit, valueIsVariable = False):
        """This calls the parent method and adds the resulting values together"""
        value2, value1 = super().opVar(varName, varValue, mem, valueIsVariable)
        return value2+value1

    def _failCondition(self, value1, value2):
        """Raises error if the user tried to add a number and a string"""
        if isinstance(value1, str) and (isinstance(value2, int) or isinstance(value2, float)):
            raise GrinOperationError("Addition Error: Attempted to add a string to a number")
        elif (isinstance(value1, int) or isinstance(value1, float)) and isinstance(value2, str):
            raise GrinOperationError("Addition Error: Attempted to add a number to a string")

class Subtraction(BaseOperation):
    """This class represents the subtraction operation"""
    def opVar(self, varName, varValue, mem: MemoryUnit, valueIsVariable = False):
        """This calls the parent method and subtracts the resulting values together"""
        value2, value1 = super().opVar(varName, varValue, mem, valueIsVariable)
        return value1-value2

    def _failCondition(self, value1, value2):
        """Raises error if a string value was attempted to be subtracted"""
        if isinstance(value1, str) or isinstance(value2, str):
            raise GrinOperationError("Subtraction Error: Attempted to subtract a string")

class Multiplication(BaseOperation):
    """This class represents the multiplication operation"""
    def opVar(self, varName, varValue, mem: MemoryUnit, valueIsVariable = False):
        """This calls the parent method and multiplies the resulting values together"""
        value2, value1 = super().opVar(varName, varValue, mem, valueIsVariable)
        return value2*value1

    def _failCondition(self, value1, value2):
        """Raises error if the user tried to multiply a float by a string"""
        if isinstance(value1, str) and isinstance(value2, float):
            raise GrinOperationError("Multiplication Error: Attempted to multiply a string by a float")
        elif isinstance(value1, float) and isinstance(value2, str):
            raise GrinOperationError("Multiplication Error: Attempted to multiply a float by a string")
        elif isinstance(value1, str) and isinstance(value2, str):
            raise GrinOperationError(
                "Multiplication Error: Attempted to multiply a string by a string")
class Division(BaseOperation):
    """This class represents the division operation"""
    def opVar(self, varName, varValue, mem: MemoryUnit, valueIsVariable = False):
        """This calls the parent method and divides the resulting values together"""
        value2, value1 = super().opVar(varName, varValue, mem, valueIsVariable)
        return value1/value2

    def _failCondition(self, value1, value2):
        """Raises error if a string value was attempted to be divided
            Also raises error to prevent divide by zero.
        """
        if isinstance(value1, str) or isinstance(value2, str):
            raise GrinOperationError("Division Error: Attempted to divide a string")
        elif value2 == 0:
            raise GrinOperationError("Division Error: Attempted to divide by zero")

