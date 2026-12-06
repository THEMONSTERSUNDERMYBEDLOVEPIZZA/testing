from computerdata import *
import time
with open("/Users/MALATEYOURWAFFLES/testing/fantasycomputertesting/SCALEdata.txt") as fi:
    for l in fi:
        tokens = l.split()
        tnum = 0
        comment = False
        if (tokens != []):
            for t in tokens:
                if (t == ";"):
                    comment = True
                if (not comment):
                    if (t == "ROMR"):
                        tokens[tnum] = ROM[int(tokens[tnum + 1])]
                        tokens.pop(tnum + 1)
                        tnum -= 1
                    elif (t == "REGR"):
                        print()
                        tokens[tnum] = registers[tokens[tnum + 1]]
                        tokens.pop(tnum + 1)
                        tnum -= 1
                        print(tnum + 1)
                    elif (t == "RAMR"):
                        tokens[tnum] = RAM[int(tokens[tnum + 1])]
                        tokens.pop(tnum + 1)
                        tnum -= 1
                else:
                    tokens.pop(tnum)
                    print(tokens)
                    tnum -= 1
                tnum += 1
            if (tokens[0] == "MOV"):
                mov("reg",tokens[1].replace(",",""),int(tokens[2]))
                if (tokens[1] == "OUT,"):
                    print(chr(registers["OUT"]),end="")
            elif (tokens[0] == "MOVRAM"):
                time.sleep(0.000001)
                mov("RAM",tokens[1].replace(",",""),int(tokens[2]))
            elif (tokens[0] == "ADD"):
                add("reg",tokens[1].replace(",",""),int(tokens[2]))
                if (tokens[1] == "OUT,"):
                    print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "SUB"):
                sub("reg",tokens[1].replace(",",""),int(tokens[2]))
                if (tokens[1] == "OUT,"):
                   print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "INC"):
                inc("reg",int(tokens[1]))
                if (tokens[1] == "OUT"):
                    print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "DEC"):
                dec("reg",int(tokens[1]))
                if (tokens[1] == "OUT"):
                    print(ord(registers["OUT"]),end="")
            elif (tokens[0] == "CLREG"):
                registers[tokens[1]] = 0x00