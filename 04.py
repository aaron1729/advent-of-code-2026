with open("inputs/04.txt", "r") as f:
    text = f.read()

barcodes = text.splitlines()

long_barcode = "".join(barcodes)

colors = {"r", "o", "y", "g", "b", "v"}

# a length `l` defines a modulus, and we must find the minimum modulus `l` such that every index mod `l` is assigned to at most one character.

def solve(barcode):
    absolute_positions = {}
    for idx, char in enumerate(barcode):
        if char in colors:
            absolute_positions[idx] = char
    # print(f"{absolute_positions = }")
    l = 1
    while True:
        # print(f"attempting with {l = }...")
        relative_positions = {}
        works = True
        for idx, char in absolute_positions.items():
            idx_mod = idx % l
            if idx_mod in relative_positions and relative_positions[idx_mod] != char:
                works = False
                l += 1
                break
            else:
                relative_positions[idx_mod] = char
                # print(f"{relative_positions = }")
        if not works:
            continue
        return l
        
total_required_1 = sum(solve(barcode) for barcode in barcodes)

print(f"{total_required_1 = }")

print(f"{solve(long_barcode) = }")