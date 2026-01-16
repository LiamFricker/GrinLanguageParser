# project3.py
#
# ICS 33 Winter 2025
# Project 3: Why Not Smile?
#
# The main module that executes your Grin interpreter.
#
# WHAT YOU NEED TO DO: You'll need to implement the outermost shell of your
# program here, but consider how you can keep this part as simple as possible,
# offloading as much of the complexity as you can into additional modules in
# the 'grin' package, isolated in a way that allows you to unit test them.

import grin

from grin.lexing import *
from grin.location import *
from grin.parsing import *
from grin.token import *
from grin.alu import *
from grin.input import *
from grin.jump import *
from grin.location import *
from grin.memory import *
from grin.print import *


def readInput() -> str:
    current = input()
    while True:#current != ".\n":
        yield current
        current = input()

def main() -> None:
    Tokens = None
    try:
        Tokens = list(parse(readInput()))

    except Exception as e:
        print(e)
        return
    subList = []

    for line in Tokens:
        if len(line) > 1:
            if line[1] is GrinToken and line[1].kind() == GrinTokenKind.COLON:
                if line[0].value() in subList:
                    print("Duplicate Sub Error")
                    return
                subList.append(line[0].value())

    try:
        lineNumber = 1
        finalOutput = grinPrint()
        MU = MemoryUnit()
        ReturnList = []
        while lineNumber <= len(Tokens):
            cat = Tokens[lineNumber-1][0].kind()
            temp = 0
            if cat.category() == GrinTokenCategory.KEYWORD:
                match cat.index():
                    case 1: #add
                        A = Addition()
                        result = A.opVar(Tokens[lineNumber - 1][temp + 1].value(),
                                  Tokens[lineNumber - 1][temp + 2].value(), MU,
                                  Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                        MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                  result)
                    case 3: #div
                        D = Division()
                        result = D.opVar(Tokens[lineNumber - 1][temp + 1].value(),
                                         Tokens[lineNumber - 1][temp + 2].value(), MU,
                                         Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                        MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                  result)
                    case 5: #end
                        finalOutput.printList()
                        return
                    case 7: #gosub
                        if len(Tokens[lineNumber - 1]) > 2:
                            value1 = MU.getValueOrVariable(Tokens[lineNumber - 1][temp + 3].value(), Tokens[lineNumber-1][temp+3].kind().index() == 11)
                            value2 = MU.getValueOrVariable(Tokens[lineNumber - 1][temp + 5].value(), Tokens[lineNumber-1][temp+5].kind().index() == 11)
                            GS = GOSUB_IF(Tokens[lineNumber - 1][temp + 1], Tokens, lineNumber,
                                          value1,
                                          Tokens[lineNumber - 1][temp + 4].kind().index(),
                                          value2)
                            if GS.isIfValid():
                                lineNumber = -1 + GS.getLine()
                                ReturnList.append(GS.returnValue())

                        else:
                            GS = GOSUB(Tokens[lineNumber - 1][temp + 1], Tokens, lineNumber)
                            lineNumber = -1 + GS.getLine()
                            ReturnList.append(GS.returnValue())
                    case 8: #goto
                        if len(Tokens[lineNumber - 1]) > 2:
                            value1 = MU.getValueOrVariable(Tokens[lineNumber - 1][temp + 3].value(), Tokens[lineNumber-1][temp+3].kind().index() == 11)
                            value2 = MU.getValueOrVariable(Tokens[lineNumber - 1][temp + 5].value(), Tokens[lineNumber-1][temp+5].kind().index() == 11)
                            GT = GOTO_IF(Tokens[lineNumber - 1][temp + 1], Tokens,
                                          value1,
                                          Tokens[lineNumber - 1][temp + 4].kind().index(),
                                          value2)
                            if GT.isIfValid():
                                lineNumber = -1 + GT.getLine()
                        else:
                            GT = GOTO(Tokens[lineNumber - 1][temp + 1], Tokens)
                            lineNumber = -1 + GT.getLine()
                    case 12: #innum
                        result = grinNumInput()
                        MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                  result)
                    case 14: #instr
                        result = grinStrInput()
                        MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                  result)
                    case 17: #let
                        MU.setVar(Tokens[lineNumber-1][temp+1].value(), Tokens[lineNumber-1][temp+2].value(), Tokens[lineNumber-1][temp+2].kind().index() == 11)
                    case 21: #mult
                        M = Multiplication()
                        result = M.opVar(Tokens[lineNumber - 1][temp + 1].value(),
                                         Tokens[lineNumber - 1][temp + 2].value(), MU,
                                         Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                        MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                  result)
                    case 23:
                        finalOutput.add(MU.getValueOrVariable(Tokens[lineNumber-1][temp+1].value(), Tokens[lineNumber-1][temp+1].kind().index() == 11))
                    case 24: #return
                        if len(ReturnList) > 0:
                            lineNumber = ReturnList[0]
                            ReturnList.pop(0)
                        else:
                            print("Return Error. Return without a GOSUB")
                            return
                    case 25: #sub
                        S = Subtraction()
                        result = M.opVar(Tokens[lineNumber - 1][temp + 1].value(),
                                         Tokens[lineNumber - 1][temp + 2].value(), MU,
                                         Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                        MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                  result)

            elif Tokens[lineNumber-1][1] == GrinTokenKind.COLON:
                cat = Tokens[lineNumber-1][2].kind()
                temp = 2
                if cat.category() == GrinTokenCategory.KEYWORD:
                    match cat.index():
                        case 1:  # add
                            A = Addition()
                            result = A.opVar(Tokens[lineNumber - 1][temp + 1].value(),
                                             Tokens[lineNumber - 1][temp + 2].value(), MU,
                                             Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                            MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                      result)
                        case 3:  # div
                            D = Division()
                            result = D.opVar(Tokens[lineNumber - 1][temp + 1].value(),
                                             Tokens[lineNumber - 1][temp + 2].value(), MU,
                                             Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                            MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                      result)
                        case 5:  # end
                            finalOutput.printList()
                            return
                        case 7:  # gosub
                            if len(Tokens[lineNumber - 1]) > 2:
                                value1 = MU.getValueOrVariable(
                                    Tokens[lineNumber - 1][temp + 3].value(),
                                    Tokens[lineNumber - 1][temp + 3].kind().index() == 11)
                                value2 = MU.getValueOrVariable(
                                    Tokens[lineNumber - 1][temp + 5].value(),
                                    Tokens[lineNumber - 1][temp + 5].kind().index() == 11)
                                GS = GOSUB_IF(Tokens[lineNumber - 1][temp + 1], Tokens, lineNumber,
                                              value1,
                                              Tokens[lineNumber - 1][temp + 4].kind().index(),
                                              value2)
                                if GS.isIfValid():
                                    lineNumber = -1 + GS.getLine()
                                    ReturnList.append(GS.returnValue())

                            else:
                                GS = GOSUB(Tokens[lineNumber - 1][temp + 1], Tokens, lineNumber)
                                lineNumber = -1 + GS.getLine()
                                ReturnList.append(GS.returnValue())
                        case 8:  # goto
                            if len(Tokens[lineNumber - 1]) > 2:
                                value1 = MU.getValueOrVariable(
                                    Tokens[lineNumber - 1][temp + 3].value(),
                                    Tokens[lineNumber - 1][temp + 3].kind().index() == 11)
                                value2 = MU.getValueOrVariable(
                                    Tokens[lineNumber - 1][temp + 5].value(),
                                    Tokens[lineNumber - 1][temp + 5].kind().index() == 11)
                                GT = GOTO_IF(Tokens[lineNumber - 1][temp + 1], Tokens,
                                             value1,
                                             Tokens[lineNumber - 1][temp + 4].kind().index(),
                                             value2)
                                if GT.isIfValid():
                                    lineNumber = -1 + GT.getLine()
                            else:
                                GT = GOTO(Tokens[lineNumber - 1][temp + 1], Tokens)
                                lineNumber = -1 + GT.getLine()
                        case 12:  # innum
                            result = grinNumInput()
                            MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                      result)
                        case 14:  # instr
                            result = grinStrInput()
                            MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                      result)
                        case 17:  # let
                            MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                      Tokens[lineNumber - 1][temp + 2].value(),
                                      Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                        case 21:  # mult
                            M = Multiplication()
                            result = M.opVar(Tokens[lineNumber - 1][temp + 1].value(),
                                             Tokens[lineNumber - 1][temp + 2].value(), MU,
                                             Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                            MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                      result)
                        case 23:
                            finalOutput.add(
                                MU.getValueOrVariable(Tokens[lineNumber - 1][temp + 1].value(),
                                                      Tokens[lineNumber - 1][
                                                          temp + 1].kind().index() == 11))
                        case 24:  # return
                            if len(ReturnList) > 0:
                                lineNumber = ReturnList[0]
                                ReturnList.pop(0)
                            else:
                                print("Return Error. Return without a GOSUB")
                                return
                        case 25:  # sub
                            S = Subtraction()
                            result = M.opVar(Tokens[lineNumber - 1][temp + 1].value(),
                                             Tokens[lineNumber - 1][temp + 2].value(), MU,
                                             Tokens[lineNumber - 1][temp + 2].kind().index() == 11)
                            MU.setVar(Tokens[lineNumber - 1][temp + 1].value(),
                                      result)
                else:
                    print("Parsing Error")
                    return
            else:
                print("Parsing Error")
                return

            lineNumber+=1
    except Exception as e:
        print(e)
        return
    finalOutput.printList()



if __name__ == '__main__':
    main()
