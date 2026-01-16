"""This module covers all the input statements used in grin"""

class GrinInputError(Exception):
    """Raised when a string is entered into a number input."""
    def __init__(self):
        super().__init__('ValueError: Expected a number input but got a string instead')

def _isNumber(in_str)-> bool:
    """This checks if a string is a valid number"""
    try:
        float(in_str)
        return True
    except ValueError:
        return False

def grinNumInput():
    """Handles INNUM input. Raises an error if a string is inputted"""
    grinIn = input()
    if _isNumber(grinIn):
        if "." in grinIn:
            return float(grinIn)
        return int(grinIn)
    else:
        raise GrinInputError

def grinStrInput() -> str:
    """Handles INSTR input."""
    grinIn = input()
    return grinIn