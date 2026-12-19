from computerdata import *
import time
linenum = 0
functions = {}
loops = {}
currfun = ""
currloop = ""
rampointers = {}
ifcont = True
def interpret(text):
        global functions
        global linenum
        global currfun
        global currloop
        global loops
        global pointers
        global rampointers
        global ifcont
        tokens = text.split()
        tnum = 0
        comment = False
        if (currfun != ""):
            functions[currfun] += text + "\n"
        if (currloop != ""):
            loops[currloop][0] += text + "\n"
        if (tokens != []):
            for t in tokens:
                if (not comment):
                    if (t == "ROMR" and currfun == ""):
                        tokens[tnum] = ROM[int(tokens[tnum + 1])]
                        tokens.pop(tnum + 1)
                        tnum -= 1
                    elif (t == "REGR" and currfun == ""):
                        tokens[tnum] = registers[tokens[tnum + 1]]
                        tokens.pop(tnum + 1)
                        tnum -= 1
                    elif (t == "RAMR" and currfun == ""):
                        tokens[tnum] = RAM[int(tokens[tnum + 1])]
                        tokens.pop(tnum + 1)
                        tnum -= 1
                    elif (t == "ORD"):
                        if (currfun == ""):
                            tokens[tnum] = ord(tokens[tnum + 1].replace(" ",""))
                    elif (t in pointers):
                        tokens[tnum] = ROM[pointers[tokens[tnum]]]
                    elif (t in rampointers):
                        tokens[tnum] = RAM[rampointers[tokens[tnum]]]
                    elif (t in ["||","|"]):
                        tokens.pop(tnum)
                        tnum -= 1
                else:
                    tnum -= 1
                tnum += 1
            tnum = 0 
            for t in tokens:
                if (t == "CONC"):
                    tokens[tnum] = tokens[tnum - 1] + tokens[tnum + 1]
                    tokens.pop(tnum - 1)
                    tnum -= 1
                    tokens.pop(tnum + 1)
                tnum += 1
            tnum = 0
            for t in tokens:
                if (isinstance(t,str)):
                    for c in t:
                        if (not comment):
                            if (c == ";"):
                                comment = True
                        if (comment):
                            tokens.pop(tnum)
                            break
                tnum += 1
            if (tokens[0] == "else"):
                if (ifcont == False):
                    ifcont = True
                if (ifcont == True):
                    ifcont = False
                tokens.pop(0)
            if (tokens[0] == "fi"):
                ifcont = True
            if (tokens[0] == "MOV" and currfun == "" and currloop == ""):
                mov("reg",tokens[1].replace(",",""),int(tokens[2]))
                if (tokens[1] == "OUT,"):
                    print(chr(registers["OUT"]),end="")
            elif (tokens[0] == "MOVRAM" and currfun == "" and currloop == "currloop"):
                time.sleep(0.000001)
                mov("RAM",int(tokens[1].replace(",","")),int(tokens[2]))
            elif (tokens[0] == "ADD" and currfun == "" and currloop == ""):
                add("reg",tokens[1].replace(",",""),int(tokens[2]))
                if (tokens[1] == "OUT,"):
                    print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "SUB" and currfun == "" and currloop == ""):
                sub("reg",tokens[1].replace(",",""),int(tokens[2]))
                if (tokens[1] == "OUT,"):
                   print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "DIV"):
                div("reg",tokens[1].replace(",",""),int(tokens[2]))
                if (tokens[1] == "OUT,"):
                   print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "INC" and currfun == "" and currloop == ""):
                inc("reg",int(tokens[1]))
                if (tokens[1] == "OUT"):
                    print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "DEC" and currfun == "" and currloop == ""):
                dec("reg",int(tokens[1]))
                if (tokens[1] == "OUT"):
                    print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "CLREG" and currfun == "" and currloop == ""):
                registers[tokens[1]] = 0x00
            elif (tokens[0] == "def" and currfun == ""):
                currfun = tokens[1]
                functions[tokens[1]] = ""
            elif (tokens[0] == "enddef" and currloop == ""):
                currfun = ""   
            elif (tokens[0] == "loop" and currfun == ""):
                loops[tokens[1]] = ["",int(tokens[2])]
                currloop = tokens[1]
            elif (tokens[0] == "ROMPOINTER" and currloop == "" and currfun == ""):
                pointers[tokens[1]] = int(tokens[2])
            elif (tokens[0] == "RAMPOINTER" and currloop == "" and currfun == ""):
                pointers[tokens[1]] = int(tokens[2])
            elif (tokens[0] == "if"):
                if (tokens[2] == "=="):
                    try:
                        if (int(tokens[1]) == int(tokens[3])):
                            ifcont = True
                        else:
                            ifcont = False
                    except:
                        if (tokens[1] == tokens[3]):
                            ifcont = True
                        else:
                            ifcont = False
                elif (tokens[2] == "!="):
                    try:
                        if (int(tokens[1]) != int(tokens[3])):
                            ifcont = True
                        else:
                            ifcont = False
                    except:
                        if (tokens[1] != tokens[3]):
                            ifcont = True
                        else:
                            ifcont = False
        linenum += 1
with open("/Users/MALATEYOURWAFFLES/testing/fantasycomputertesting/SCALEdata.txt") as fi:
    for l in fi:
        interpret(l)
        if (l.split()[0] in functions):
            tokens = ["fun"] + l.split()
            execute = functions[tokens[1]].replace("\t","")
            if (len(tokens) >= 3):
                execute = execute.replace("$1",tokens[2])
            if (len(tokens) >= 4):
                execute = execute.replace("$2",tokens[3])
            if (len(tokens) >= 5):
                execute = execute.replace("$3",tokens[4])
            if (len(tokens) >= 6):
                execute = execute.replace("$4",tokens[5])
            if (len(tokens) >= 7):
                execute = execute.replace("$5",tokens[6])
            for line in execute.splitlines():
                interpret(line)
                if (len(line.split()) == 1):
                    if (line.split()[0] == "endloop" and currfun == ""):
                        loop = loops[currloop]
                        currloop = ""
                        for i in range(loop[1]):
                            for lline in loop[0].splitlines():
                                interpret(lline.replace("$x",str(i)).replace("\t",""))
        elif (l.split()[0] == "endloop" and currfun == ""):
            for i in range(loops[currloop][1]):
                for line in loops[currloop][0].splitlines():
                    interpret(line.replace("$x",str(i)).replace("\t",""))