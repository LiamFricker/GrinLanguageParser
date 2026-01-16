class MemoryUnit:
    """
    Stores all the variables to be accessed in the grin program.
    Includes many helper functions to help with accessing the variables,
    changing the variables, and verifying them.
    """
    def __init__(self):
        """Initializes the Variable Dict"""
        self._memoryDict = {}

    def getVar(self, varName):
        """Returns a value from the given variable name. If the variable doesn't
        exist, it returns 0"""
        return self._memoryDict[varName] if varName in self._memoryDict else 0

    def getValueOrVariable(self, varValue, valueIsVariable = False):
        """Either returns the value or the value of the variable"""
        if valueIsVariable:
            return self._memoryDict[varValue] if varValue in self._memoryDict else 0
        else:
            return varValue

    def setVar(self, varName, varValue, valueIsVariable = False):
        """Assigns a value to the variable specified"""
        value = self.getValueOrVariable(varValue, valueIsVariable)
        self._memoryDict[varName] = value

