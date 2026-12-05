import aoc
contents = aoc.get_input(2026, 5).strip()
del aoc

# ---

buttons = contents.split(" ")
buttons = [b.strip("[").strip("]") for b in buttons]

print(buttons)

numbers = set()

def rec(c, i):
    if c == "": c = "0"
    if i == 0:
        numbers.add(int(c))
        return

    for b in buttons:
        if b == "bksp":
            rec(c[:-1], i-1)
        elif b == "oct":
            rec(
                oct(int(c))[2:], i-1)
        elif b[0] == "*":
            op = int(b[1:])
            rec(
                str(
                    int(c) * op
                ), i-1
            )
        elif b[0] == "/":
            op = int(b[1:])
            rec(
                str(
                    int(int(c) // op)
                ), i-1
            )
        elif "->" in b:
            _in, _out = b.split("->")
            rec(c.replace(_in, _out), i-1)
        else:
            if c != "0":
                rec(c + b, i-1)
            else:
                rec(b, i-1)

rec("0", 3)
print(sum(numbers))
        