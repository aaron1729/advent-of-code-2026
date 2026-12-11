with open("inputs/11.txt", "r") as f:
    lines = f.read().splitlines()

instruction_lists = [line.split(" ") for line in lines]

# with no `if` clause
def run_simple(instruction_list, acc):
    assert len(instruction_list) == 5, "simple instructions should have length 5"
    if instruction_list[3] == "+":
        return acc + int(instruction_list[4])
    elif instruction_list[3] == "-":
        return int(instruction_list[2]) - acc
    else:
        raise ValueError("case not handled in `run_simple`")

# with or without `if` clause
def run(instruction_list, acc):
    if len(instruction_list) == 5:
        return run_simple(instruction_list, acc)
    assert len(instruction_list) == 9, "non-simple instructions should have length 9"
    threshold = int(instruction_list[-1])
    # check the `if` statement.
    if_holds = None
    if instruction_list[-2] == "<":
        if_holds = (acc < threshold)
    elif instruction_list[-2] == ">":
        if_holds = (acc > threshold)
    else:
        raise ValueError("failed to handle comparison")
    if if_holds is False:
        return acc
    else:
        return run_simple(instruction_list[:5], acc)

acc = 2026
for instruction_list in instruction_lists:
    acc = run(instruction_list, acc)

print(f"{acc = }")