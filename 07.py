from collections import defaultdict

with open("inputs/07.txt", "r") as f:
    lines = f.read().splitlines()

class LocationInfo:
    def __init__(self):
        self.location: tuple|None = None
        self.froms = [] # e.g. ((17,-161), "A") means "is +17,-171 from A"
        self.betweens = [] # e.g. ("F",'C") means "is between "F" and "C"

instructions = defaultdict(LocationInfo)

def str_to_vect(s):
    x_str, y_str = s.split(",")
    return int(x_str), int(y_str)

for line in lines:
    l = line.split(" ")
    loc = l[0]
    if l[2] == "at":
        instructions[loc].location = str_to_vect(l[-1])
    elif l[-2] == "from":
        instructions[loc].froms.append((str_to_vect(l[2]), l[-1]))
    elif l[2] == "between":
        instructions[loc].betweens.append((l[-3], l[-1]))
    else:
        raise ValueError("case not handled")

print(f"{len(instructions) = }")

for k, v in instructions.items():
    if len(v.froms) > 2 or len(v.betweens) > 2:
        print(f"{k}:\n\tlocation: {v.location}\n\tfroms: {v.froms}\n\tbetweens: {v.betweens}")
# many of the `LocationInfo` objects have `froms` or `betweens` of length 2. just a few have such of length 3.

