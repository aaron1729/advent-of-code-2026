from collections import defaultdict

with open("inputs/06.txt", "r") as f:
    lines = f.read().splitlines()

# store adjacencies as a dict of sets.

neighbors = defaultdict(set)

for line in lines:
    source_str, targets_str = line.split("-")
    source = int(source_str)
    targets = [int(target_str) for target_str in targets_str.split(",")]
    for target in targets:
        neighbors[source].add(target)
        neighbors[target].add(source)

# find the four corners.

for vertex, neighbs in neighbors.items():
    if len(neighbs) <= 2:
        print(f"{vertex=}: {neighbs=}")

    # vertex=903: neighbs={123, 1260}
    # vertex=1043: neighbs={856, 774}
    # vertex=44: neighbs={737, 1346}
    # vertex=749: neighbs={1393, 62}

# to find the middle vertex, proceed diagonally from a corner.

starting_corner = 903
diagonal = [starting_corner]

to_visit = neighbors[starting_corner]
while to_visit:
    stars = []
    for node in to_visit:
        stars.append(neighbors[node])
    intersection = stars[0] & stars[1]
    intersection.remove(diagonal[-1])
    new_vertex, = intersection
    diagonal.append(new_vertex)
    to_visit = neighbors[new_vertex] - to_visit

# diagonal = [903, 1468, ..., 883, 749], length is 41

middle_idx = len(diagonal) // 2

print(f"{diagonal[middle_idx] = }")

#####

# walk through the grid of lights lexicographically w.r.t. an arbitrary initial orientation.
# along the way, note the locations of the IDs 1, 2, 3, and 2026.
# then, find the affine-linear transformation R^2 -> R^2 that behaves as indicated on the lights with IDs 1, 2, and 3,
# and apply it to the location of the light with ID 2026.

# read out a row beginning at starting_corner (previously chosen to be 903), as follows.
    # at the initial vertex, choose one of the two neighbors.
    # thereafter, look at all of its neighbors and proceed towards the one that
        # hasn't been reached yet and
        # has <4 neighbors.
    # stop after the row is as long as the diagonal.
# get the leftmost column in the same way, to use for initializing the remaining rows.

grid = []
row_0 = [903, 123]
col_0 = [903, 1260]
indices_to_watch_for = {1, 2, 3, 2026}
coords = {}

for l in [row_0, col_0]:
    while len(l) < len(diagonal):
        possible_next_vertices = neighbors[l[-1]]
        next_vertex = -1 # dummy value, just to declare type (int)
        for vertex in possible_next_vertices:
            if (len(neighbors[vertex]) < 4) and (vertex != l[-2]):
                next_vertex = vertex
        if next_vertex in indices_to_watch_for:
            print(f"found {next_vertex = }")
            if l is row_0:
                coords[next_vertex] = (0, len(row_0))
            elif l is col_0:
                coords[next_vertex] = (len(col_0), 0)
        l.append(next_vertex)

print(f"{row_0 = }\n{col_0 = }")
# row_0 = [903, 123, ..., 44]
# col_0 = [903, 1260, ..., 1043]

grid.append(row_0)

for row_idx in range(1, len(diagonal)):
    row = [col_0[row_idx]]
    while len(row) < len(diagonal):
        # to find the new vertex, intersect the neighbors of the vertices to the left and below and discard the vertex that's already appeared.
        vertex_left = row[-1]
        vertex_below = grid[-1][len(row)]
        possible_next_vertices = neighbors[vertex_left] & neighbors[vertex_below]
        possible_next_vertices.remove(grid[-1][len(row) - 1])
        next_vertex = possible_next_vertices.pop()
        if next_vertex in indices_to_watch_for:
            coords[next_vertex] = (len(grid), len(row))
            print(f"{next_vertex = }, and {coords[next_vertex] = }")
        row.append(next_vertex)
    grid.append(row)

print("THE GRID:")

for row in grid:
    print(row)

for k, v in coords.items():
    print(f"{k}: {v}")
# reordered (just to keep from getting confused), these are:
# 1: (4, 27)
# 2: (33, 9)
# 3: (9, 36)
# 2026: (14, 12)

# to check non-collinearity (even though it's implicitly guaranteed), we compute that
    # coords[2] - coords[1] = (33, 9) - (4, 27) = (29, -18)
    # coords[3] - coords[1] = (9, 36) - (4, 27) = (5, 9)
# and these are clearly linearly independent.

# so, there exists a unique affine-linear transformation F : R^2 -> R^2 characterized by the facts that
    # F(coords[1]) = (47, 30),
    # F(coords[2]) = (29, 59), and
    # F(coords[3]) = (56, 35)
# (as dictated in the problem statement).
# now, as an affine-linear transformation, F necessarily takes the form
    # F(x, y) = (ax + by + c, dx + ey + f),
# and the above three 2d equations unfold into the six scalar equations
    # 47 =  4 * a + 27 * b + 1 * c
    # 29 = 33 * a +  9 * b + 1 * c
    # 56 =  9 * a + 36 * b + 1 * c
    #####
    # 30 =  4 * d + 27 * e + 1 * f
    # 59 = 33 * d +  9 * e + 1 * f
    # 35 =  9 * d + 36 * e + 1 * f
# which decompose into two (decoupled) sets of three equations each.
# to solve both at once, we can once-and-for-all find the inverse of the 3x3 matrix
# [ 4, 27, 1]
# [33,  9, 1]
# [ 9, 36, 1]
# and this is
# (1 / 351) * [-27,  9, 18]
#             [-24, -5, 29]
#             [1107, 99, -855]
# so that we obtain
    # (a, b, c) = (1 / 351) * (0, 351, 7020) = (0, 1, 20),
    # (d, e, f) = (1 / 351) * (351, 0, 9126) = (1, 0, 26).
# and so finally, we compute that
# F(coords[2026])[0] = F((14, 12))[0] = (0 * 14 + 1 * 12 + 20) = 32,
# F(coords[2026])[1] = F((14, 12))[1] = (1 * 14 + 0 * 12 + 26) = 40.