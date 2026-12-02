with open("inputs/02.txt", "r") as f:
    s = f.read()

pattern = "roygbv"
position = {char: idx for idx, char in enumerate(pattern)}

def dist(old, new):
    if old == new:
        return 6
    return (position[new] - position[old]) % 6

total_distance_1 = 0
curr = "r"
for char in s:
    total_distance_1 += dist(curr, char)
    curr = char

print(f"{total_distance_1 = }")

#####

# part 2: the obvious greedy algorithm suffices, by induction.

counter = {}
for char in s:
    counter[char] = counter.get(char, 0) + 1

curr = "r"
total_distance_2 = 0
while sum(counter.values()):
    max_distance = float("-inf")
    best_char = None
    for char in counter:
        if not counter[char]:
            continue
        if dist(curr, char) > max_distance:
            max_distance = dist(curr, char)
            best_char = char
    curr = best_char
    counter[best_char] -= 1
    total_distance_2 += max_distance

print(f"{total_distance_2 = }")