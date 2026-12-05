import aoc
contents = aoc.get_input(2026, 5).strip()
del aoc

# ---

buttons = contents.split(" ")
buttons = [b.strip("[").strip("]") for b in buttons]

s = 0

steps = {"0"}
visited = set()


length = 4

while steps:
    c = steps.pop()
    if c == "": c = "0"
    if c in visited: continue
    for b in buttons:
        if b == "bksp":
            temp = c[:-1]
            steps.add(temp)
            
        elif b == "oct":

            temp = oct(int(c))[2:]
            if len(temp) <= length:
                steps.add(temp)

            
        elif b[0] == "*":
            op = int(b[1:])
            temp = str(
                    int(c) * op
                )
            if len(temp) <= length:
                steps.add(temp)


        elif b[0] == "/":
            op = int(b[1:])
            temp = str(
                    int(int(c) // op)
                )
            if len(temp) <= length:
                steps.add(temp)
        elif "->" in b:
            _in, _out = b.split("->")
            temp = c.replace(_in, _out)
            if len(temp) <= length:
                steps.add(temp)
        else:
            if c != "0":
                temp = c + b
            else:
                temp = b
            if len(temp) <= length:
                steps.add(temp)
    visited.add(c)




print(sum(map(int, visited)))