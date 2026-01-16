#Custom module to handle the printing standards
class grinPrint:
    """Stores a list of output messages to be printed at the end of
    a grin program. A user can add a message to be printed using the
    add function
    """
    def __init__(self):
        """Initializes the list of outputs"""
        self._outputList = []

    def add(self, value) -> None:
        """Adds the value to this list. The value should be a string or a number"""
        self._outputList.append(value)

    def printList(self) -> None:
        """Prints out all the outputs in the output list"""
        for o in self._outputList:
            print(o)