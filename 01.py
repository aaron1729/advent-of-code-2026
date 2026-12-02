with open("inputs/01.txt", "r") as f:
    nums = [int(line) for line in f.readlines()]

counter = {}
for num in nums:
    counter[num] = counter.get(num, 0) + 1

tups = [(v, k) for k, v in counter.items()]
tups.sort(reverse=True)

top_prod = 1
for _, num in tups[:3]:
    top_prod *= num

bottom_prod = 1
for _, num in tups[-3:]:
    bottom_prod *= num

print(f"{top_prod = }, {bottom_prod = }")