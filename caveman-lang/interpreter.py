import json
from pathlib import Path

with open("/workspaces/testing/caveman-lang/syntax.json") as syntaxfile:
    syntax = json.load(syntaxfile)

content = Path("/workspaces/testing/caveman-lang/data.txt").read_text(encoding="utf-8")
lexedcontent = ""

for line in content.splitlines():
    linestr = ""
    for c in line:
        if (c != " " and c != ";" and c != "."):
            linestr += c
        elif (c == " " or c == ";" or c == "."):
            if(linestr in syntax):
                lexedcontent += syntax[linestr]
print(lexedcontent)