from collections import defaultdict
# from dataclasses import dataclass

with open("inputs/07.txt", "r") as f:
    lines = f.read().splitlines()

# essentially a dataclass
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

print(f"{len(lines) = }") # 811 – the number of lines in the input
print(f"{len(instructions) = }") # 609 – the number of locations

for k, v in instructions.items():
    if len(v.froms) > 2 or len(v.betweens) > 2:
        print(f"{k}:\n\tlocation: {v.location}\n\tfroms: {v.froms}\n\tbetweens: {v.betweens}")
        # print(f"all in one: {v}")
# many of the `LocationInfo` objects have `froms` or `betweens` of length 2. just a few have such of length 3.

for k, v in instructions.items():
    if v.location is not None:
        print(f"{k} is at {v.location}")
# many locations are already given.

print(f"{instructions['D'] = }")

# try just brute-force processing it all.
# in short, a "from" dictates a particular difference vector between two points, while a "between" dictates a particular relationship between three points.
# note that we should probably record the "from" relations in a symmetric way.
    # for instance, if we want the location of A and we have the location of B, but we only have instructions of the form "A is `vect_1` from C" and "B is `vect_2` from C", then we won't discover the location of A unless we just decide to propagate the knowledge of C's location arbitrarily. it'd be much more efficient to reverse the second to the equivalent formulation "C is `-vect_2` from B".

