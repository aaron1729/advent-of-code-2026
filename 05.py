with open("inputs/05.txt", "r") as f:
    text = f.read()

op_strings = text.split(" ")

def operation(op_string):
    op_string = op_string[1: -1] # strip brackets
    if op_string[0].isdigit() and "->" not in op_string:
        def append(curr):
            num = int(op_string)
            return (10 * curr) + num
        return append
    elif op_string[0] == "*":
        def mult(curr):
            num = int(op_string[1: ])
            return curr * num
        return mult
    elif op_string[0] == "/":
        def div(curr):
            num = int(op_string[1: ])
            return curr // num
        return div
    elif "->" in op_string:
        def replace(curr):
            idx = op_string.find("->")
            source_num_str = op_string[: idx]
            target_num_str = op_string[idx + 2: ]
            return int(str(curr).replace(source_num_str, target_num_str))
        return replace
    elif op_string == "oct":
        def oct(curr):
            output_list = []
            while curr:
                output_list.append(curr % 8)
                curr //= 8
            output = 0
            for idx, digit in enumerate(output_list):
                output += digit * (10 ** idx)
            return output
        return oct
    elif op_string == "bksp":
        def bksp(curr):
            return curr // 10
        return bksp

operations = [operation(op_string) for op_string in op_strings]

# store 2-tuples of a number and how many button-presses we've used to get to it.
stack_1 = [(0, 0)]
values_reached_1 = set()

while stack_1:
    num, num_button_presses = stack_1.pop()
    values_reached_1.add(num)
    if num_button_presses < 3:
        for op in operations:
            stack_1.append((op(num), num_button_presses + 1))

print(f"{sum(values_reached_1) = }")

#####

# now, we only need to track what we've reached – no count of button-presses necessary.
stack_2 = [0]
values_reached_2 = set()

while stack_2:
    num = stack_2.pop()
    values_reached_2.add(num)
    for op in operations:
        new_num = op(num)
        if (new_num not in values_reached_2) and (new_num < 10_000):
            stack_2.append(new_num)

print(f"{sum(values_reached_2) = }")