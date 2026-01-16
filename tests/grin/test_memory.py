from grin.memory import MemoryUnit
import unittest

class TestGrinMemory(unittest.TestCase):

    def test_grinMemoryInitializesEmpty(self) -> None:
        MU = MemoryUnit()
        self.assertEqual(MU._memoryDict, {})

    def test_GetVarReturns0WhenNotFound(self) -> None:
        MU = MemoryUnit()
        value = MU.getVar("me")
        self.assertEqual(value, 0)

    def test_SetVarInitializesVariable(self) -> None:
        MU = MemoryUnit()
        MU.setVar("me",1, False)
        self.assertEqual(MU.getVar("me"), 1)

    def test_GetVarReturnsCorrectValue(self) -> None:
        MU = MemoryUnit()
        MU.setVar("me",1, False)
        MU.setVar("meep", 10, False)
        self.assertEqual(MU.getVar("me"), 1)

    def test_SetVarOverwritesVariables(self) -> None:
        MU = MemoryUnit()
        MU.setVar("me",1, False)
        MU.setVar("me", 10, False)
        self.assertEqual(MU.getVar("me"), 10)

    def test_SetVarWorksWithVariableValue(self) -> None:
        MU = MemoryUnit()
        MU.setVar("me",1, False)
        MU.setVar("meep", "me", True)
        self.assertEqual(MU.getVar("meep"), 1)

    def test_SetVarWorksWithNoVariable(self) -> None:
        MU = MemoryUnit()
        MU.setVar("meep", "me", True)
        self.assertEqual(MU.getVar("meep"), 0)

    #getValueOrVariable() doesn't need to be tested since SetVar has already checked all its pathways.


