from collections import defaultdict
# from dataclasses import dataclass

with open("inputs/07.txt", "r") as f:
    lines = f.read().splitlines()

# we want to store these instructions, one for each type (1-ary, 2-ary, and 3-ary).
# additionally, for each location (named by a unique sequence of capital letters) we want to record the instructions that pertain to it. these can form a set.
# however, we may as well just keep the coordinates (i.e. 1-ary instructions) directly attached to the location.

class LocationInfo:
    def __init__(self):
        self.coordinates = None
        self.relevant_instructions = set() # pointer to the 2- and 3-ary instructions that contain this.

locations = defaultdict(LocationInfo)

# do this one just for symmetry, and so they can be queued.
class UnaryInstruction:
    def __init__(self, name, coordinates, original_string):
        self.name = name # str
        self.coordinates = coordinates # 2-tuple of ints
        self.original_string = original_string

class BinaryInstruction:
    def __init__(self, source, target, difference, original_string):
        self.source = source # str
        self.target = target # str
        self.difference = difference # 2-tuple of ints
        self.num_locations_unspecified = 2
        self.original_string = original_string

class TernaryInstruction:
    def __init__(self, source, middle, target, original_string):
        self.source = source # str
        self.middle = middle # str
        self.target = target # str
        self.num_locations_unspecified = 3
        self.original_string = original_string

instruction_sets = {
    1: set(),
    2: set(),
    3: set()
}

def str_to_vect(s):
    x_str, y_str = s.split(",")
    return int(x_str), int(y_str)

for line in lines:
    l = line.split(" ")
    if l[2] == "at":
        name = l[0]
        if name not in locations:
            locations[name] # just initialize it, no need to story unary instructions
        coordinates = str_to_vect(l[-1])
        unary_instruction = UnaryInstruction(name, coordinates, line)
        instruction_sets[1].add(unary_instruction)
    elif l[-2] == "from":
        source = l[-1] # omfg, this was `l[0]`...!!!
        target = l[0] # omfg, this was `l[-1]`...!!!
        difference = str_to_vect(l[2])
        binary_instruction = BinaryInstruction(source, target, difference, line)
        instruction_sets[2].add(binary_instruction)
        for node in [source, target]:
            locations[node].relevant_instructions.add(binary_instruction)
    elif l[2] == "between":
        source = l[3] # omfg, this was `l[4]`...!!!
        middle = l[0]
        target = l[-1]
        ternary_instruction = TernaryInstruction(source, middle, target, line)
        instruction_sets[3].add(ternary_instruction)
        for node in source, middle, target:
            locations[node].relevant_instructions.add(ternary_instruction)
    else:
        raise ValueError("case not handled")

print(f"{len(lines) = }") # 811 – the number of lines in the input
for arity in [1, 2, 3]:
    print(f"at {arity=}, {len(instruction_sets[arity])=}")
# 118, 344, 349 (and sum is indeed 811)

ripe_instructions = set()

for unary_instruction in instruction_sets[1]:
    name = unary_instruction.name
    coordinates = unary_instruction.coordinates
    locations[name].coordinates = coordinates
    for instruction in locations[name].relevant_instructions:
        instruction.num_locations_unspecified -= 1
        if instruction.num_locations_unspecified == 1:
            ripe_instructions.add(instruction)

# and now, the real work begins!

def add_2d(vect_0, vect_1):
    return (vect_0[0] + vect_1[0], vect_0[1] + vect_1[1])

def negate_2d(vect):
    return (-vect[0], -vect[1])

def halve_2d(vect):
    # assert (vect[0] % 2 == 0) and (vect[1] % 2 == 0), f"tried to integer-halve {vect=}"
    return (vect[0] / 2, vect[1] / 2)

def decrement_relevant_instructions(name):
    for relevant_instruction in locations[name].relevant_instructions:
        relevant_instruction.num_locations_unspecified -= 1
        if relevant_instruction.num_locations_unspecified == 1:
            ripe_instructions.add(relevant_instruction)
    return

def process_binary_instruction(instruction):
    source = instruction.source
    target = instruction.target
    if not any(locations[node].coordinates is None for node in [source, target]):
        print("early-return, binary instruction is pre-processed!")
        return
    difference = instruction.difference
    if locations[target].coordinates is None:
        changed = target
        locations[target].coordinates = add_2d(locations[source].coordinates, difference)
    elif locations[source].coordinates is None:
        changed = source
        locations[source].coordinates = add_2d(locations[target].coordinates, negate_2d(difference))
    else:
        raise ValueError(f"unhandled error in `process_binary_exception`")
    decrement_relevant_instructions(changed)
    return

def process_ternary_instruction(instruction):
    source = instruction.source
    middle = instruction.middle
    target = instruction.target
    if not any(locations[node].coordinates is None for node in [source, middle, target]):
        print("early-return, ternary instruction is pre-processed!")
        return
    if locations[target].coordinates is None:
        changed = target
        difference = add_2d(locations[middle].coordinates, negate_2d(locations[source].coordinates))
        locations[target].coordinates = add_2d(locations[middle].coordinates, difference)
    elif locations[source].coordinates is None:
        changed = source
        difference = add_2d(locations[middle].coordinates, negate_2d(locations[target].coordinates))
        locations[source].coordinates = add_2d(locations[middle].coordinates, difference)
    elif locations[middle].coordinates is None:
        changed = middle
        full_difference = add_2d(locations[target].coordinates, negate_2d(locations[source].coordinates))
        difference = halve_2d(full_difference)
        locations[middle].coordinates = add_2d(locations[source].coordinates, difference)
    else:
        raise ValueError("unhandled error in `process_ternary_instruction`")
    decrement_relevant_instructions(changed)
    return

def process_instruction(instruction):
    if isinstance(instruction, BinaryInstruction):
        return process_binary_instruction(instruction)
    elif isinstance(instruction, TernaryInstruction):
        return process_ternary_instruction(instruction)
    else:
        raise ValueError("unhandled error in `process_instruction`")

while ripe_instructions:
    instruction = ripe_instructions.pop()
    process_instruction(instruction)

def print_coordinates(name):
    print(f"{name} is at {locations[name].coordinates}")

print_coordinates("SHOVEL")
# (14174.0, 16656.0)

for instruction in instruction_sets[3]:
    if instruction.middle == "X" and instruction.source == "QP" and instruction.target == "JVCWK":
        print(f"{instruction.num_locations_unspecified = }")

print_coordinates("X") # None!

def print_all_relevant_instructions(name):
    for instruction in locations[name].relevant_instructions:
        print(instruction.original_string)

print("=====")

print_all_relevant_instructions("X")
# X is between QP and JVCWK
# new:
    # QP
    # JVCWK

print_coordinates("QP")
# None

print_coordinates("JVCWK")
# None

print("=====")

print_all_relevant_instructions("QP")
# X is between QP and JVCWK
# QP is between SCD and TFDGSW
# new:
    # SCD
    # TFDGSW

print_coordinates("SCD")
# None

print_coordinates("TFDGSW")
# None

print("=====")

print_all_relevant_instructions("JVCWK")
# X is between QP and JVCWK
# NVFK is between RD and JVCWK

print("=====")

