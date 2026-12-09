from functools import cache
import math

with open("inputs/08.txt", "r") as f:
    lines = f.read().splitlines()

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])

print(f"{seed = }, {len(seed) = }, {start = }, {length = }")

# say the seed has N characters. write `s` for the full (putative) infinite string.
# at step K (considered as 1-indexed) we append K characters, after which point there are N + K*(K+1)/2 chars total.
# for fixed X, we'll want to find the largest K such that K*(K+1)/2 <= X, or equivalently K*(K+1) - 2*X <= 0. the LHS (as a function of K) is an upwards-facing parabola, so we want the floor of the larger root. the LHS expands as
# (K**2) + K - 2*X
# so by the quadratic formula the root is:
# (-1 + sqrt(1 + 8*X)) / 2
# so let's just compute that float, then take its floor.



@cache
def get_seed_idx(idx):
    if idx < 0:
        raise ValueError("`idx` should be nonnegative")
    if idx < len(seed):
        return idx
    
    # first, find how many full blocks are added _before_ we reach `idx`.
    X = idx - len(seed)
    positive_root = (-1 + math.sqrt(1 + 8 * X)) / 2
    num_full_blocks = math.floor(positive_root)
    block_num_containing_idx = num_full_blocks + 1
    # starting index for the block containing `idx`
    start_idx = len(seed) + num_full_blocks * (num_full_blocks + 1) // 2
    idx_of_idx_in_block = (start_idx + block_num_containing_idx) - idx - 1
    idx_copied_from = block_num_containing_idx + idx_of_idx_in_block - 1
    return get_seed_idx(idx_copied_from)

# test from example
# for i in range(58, 70):
#     print(f"{i=}\n\t{get_seed_idx(i) = }\n\tchar={seed[get_seed_idx(i)]}")

# i=58
#         get_seed_idx(i) = 2
#         char=c
# i=59
#         get_seed_idx(i) = 3
#         char=d
# i=60
#         get_seed_idx(i) = 2
#         char=c
# i=61
#         get_seed_idx(i) = 4
#         char=e
# i=62
#         get_seed_idx(i) = 0
#         char=a
# i=63
#         get_seed_idx(i) = 2
#         char=c
# i=64
#         get_seed_idx(i) = 1
#         char=b
# i=65
#         get_seed_idx(i) = 4
#         char=e
# i=66
#         get_seed_idx(i) = 3
#         char=d
# i=67
#         get_seed_idx(i) = 4
#         char=e
# i=68
#         get_seed_idx(i) = 0
#         char=a
# i=69
#         get_seed_idx(i) = 2
#         char=c

# the correct answer of "dceacbed" begins at i=59 (so the example must use 1-indexed numbering).

def get_password(start=start, length=length):
    output_list = []
    idx = start - 1
    while len(output_list) < length:
        char_idx = get_seed_idx(idx)
        char = seed[char_idx]
        output_list.append(char)
        idx += 1
    output = "".join(output_list)
    return output

print(f"{get_password() = }")

to_add = 100000000000000

print(f"{get_password(start + to_add) = }")