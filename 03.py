from collections import defaultdict

with open("inputs/03.txt", "r") as f:
    lines = f.readlines()

trees_lists = defaultdict(list)
trees_sets = defaultdict(set)
rows_with_trees = []
for row_idx, line in enumerate(lines):
    for col_idx, char in enumerate(line):
        if char == "#":
            trees_lists[row_idx].append(col_idx)
            trees_sets[row_idx].add(col_idx)
    if row_idx in trees_lists and trees_lists[row_idx]:
        rows_with_trees.append(row_idx)

square_count_1 = 0

# run top-left ~> top-right ~> bottom two
for row_idx_upper in rows_with_trees:
    for i, col_idx_left in enumerate(trees_lists[row_idx_upper]):
        # check each node to the right
        for col_idx_right in trees_lists[row_idx_upper][i + 1:]:
            side_length = col_idx_right - col_idx_left
            row_idx_lower = row_idx_upper + side_length
            if row_idx_lower in trees_sets:
                col_indices_lower = trees_sets[row_idx_lower]
                # check whether two lower nodes are present
                if (col_idx_left in col_indices_lower) and (col_idx_right in col_indices_lower):
                    square_count_1 += 1

print(f"{square_count_1 = }")

#####

square_count_2 = square_count_1

# we already counted grid-aligned squares, so it remains to count the rest.
# assume (WLOG) that the starting node is uniquely uppermost.
# among the next two nodes, there must be one each of strictly lower & strictly higher `col_idx`.
# so (WLOG) just count based on the one that's down-and-left.

for i, row_idx_top in enumerate(rows_with_trees):
    for col_idx_top in trees_lists[row_idx_top]:
        for row_idx_left in rows_with_trees[i + 1:]:
            for col_idx_left in trees_lists[row_idx_left]:
                if (col_idx_left < col_idx_top):
                    # orient such that both differences are positive
                    dx = col_idx_top - col_idx_left # expected
                    dy = row_idx_left - row_idx_top # unexpected
                    # check for the right node
                    row_idx_right = row_idx_top + dx
                    col_idx_right = col_idx_top + dy
                    if (row_idx_right in trees_sets) and (col_idx_right in trees_sets[row_idx_right]):
                        # check for the bottom node
                        row_idx_bottom = row_idx_left + dx
                        col_idx_bottom = col_idx_left + dy
                        if (row_idx_bottom in trees_sets) and (col_idx_bottom in trees_sets[row_idx_bottom]):
                            square_count_2 += 1

print(f"{square_count_2 = }")