import json
from pathlib import Path

variables = {}

with open("/workspaces/testing/alphabet-esolang/tokens.json", "r", encoding="utf-8") as file:
    tokens = json.load(file)

content = Path("/workspaces/testing/alphabet-esolang/data.txt").read_text(encoding="utf-8")
lexedcontent = ""

for line in content.splitlines():
    for c in line:
        if (c in tokens):
            lexedcontent += (tokens[c])
        else:
            lexedcontent += c
lexedlines = []
for line in lexedcontent.splitlines():
    toklist = []
    toklist = line.split()
    lexedlines.append(toklist)
lineno = 0
for line in lexedlines:
    if (line[0] == "VAR" and line[2] == "VAL" and not line[1] in variables):
        if (len(line) == 6):
            if (line[3] in variables):
                line[3] = variables[line[3]]
            if (line[5] in variables):
                line[5] = variables[line[5]]
            if (line[4] == "ADD"):
                try:
                    variables[line[1]] = int(line[3]) + int(line[5])
                except:
                    variables[line[1]] = line[3] + line[5]
            elif (line[4] == "SUB"):
                try:
                    variables[line[1]] = int(line[3]) - int(line[5])
                except:
                    variables[line[1]] = line[3] - line[5]

        else:
            if (line[3] in variables):
                line[3] = variables[line[3]]
            try:
                variables[line[1]] = int(line[3])
            except:
                variables[line[1]] = line[3]
    elif (line[0] == "MOV" and line[1] in variables):
        if (len(line) == 5):
            if (line[2] in variables):
                line[2] = variables[line[2]]
            if (line[4] in variables):
                line[4] = variables[line[4]]
            if (line[3] == "ADD"):
                try:
                    variables[line[1]] = int(line[2]) + int(line[4])
                except:
                    variables[line[1]] = line[2] + line[4]
            elif (line[3] == "SUB"):
                try:
                    variables[line[1]] = int(line[2]) - int(line[4])
                except:
                    variables[line[1]] = line[2] - line[4]
        else:
            if (line[2] in variables):
                line[2] = variables[line[2]]
            try:
                variables[line[1]] = int(line[2])
            except:
                variables[line[1]] = line[2]
    elif (line[0] == "LOG"):
        if (line[1] in variables):
            line[1] = variables[line[1]]
        print(line[1]) 
    lineno += 1