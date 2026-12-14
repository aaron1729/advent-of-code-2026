from collections import deque

with open("inputs/09-ex1.txt", "r") as f:
    lines = f.read().splitlines()

height = len(lines)
width = len(lines[0])

print(f"{height = }, {width = }")

# convert from a list of strings to a list of lists so that we can mutate individual characters.
lines = [list(line) for line in lines]

to_visit = deque()

for row_idx, line in enumerate(lines):
    for col_idx, char in enumerate(line):
        if char == ".":
            to_visit.append((row_idx, col_idx))

# neighbors effectively have three possible types:
    # blocked (i.e. we know definitively that we _cannot_ flow in that direction);
    # connected (i.e. we know definitively that we _must_ flow in that direction);
    # unknown (i.e. it is possible but not yet definitely known that we could flow in that direction).
# for coordinates at an edge (or corner), we should of course simply consider the missing neighbors as "blocked".

# for each direction, record the set of traces that would flow back to the current square.
connectors = {
    (-1, 0): {"7", "|", "F"}, # up
    (1, 0): {"J", "|", "L"}, # down
    (0, -1): {"L", "-", "F"}, # left
    (0, 1): {"J", "-", "7"} # right
}

def classify_neighbors(coords):
    r, c = coords
    blocked = set()
    connected = set()
    unknown = set()
    for vector, connector_set in connectors.items():
        dr, dc = vector
        r_n = r + dr
        c_n = c + dc
        if not ((0 <= r_n < height) and (0 <= c_n < width)):
            blocked.add((r_n, c_n))
            continue # to the next iteration of the `for` loop
        # otherwise, get the neighbor and characterize it.
        neighbor_char = lines[r_n][c_n]
        if neighbor_char in connector_set:
            connected.add((r_n, c_n))
        elif neighbor_char == ".":
            unknown.add((r_n, c_n))
        else:
            # note that this includes not just "#", but all  traces that are not in `connector_set`.
            blocked.add((r_n, c_n))
    return {
        "blocked": blocked,
        "connected": connected,
        "unknown": unknown
    }

# for each trace, indicate which vectors it connects. (use the trace as the key, since it's immutable.)
answers = {
    "7": {(0, -1), (1, 0)}, # left, down
    "|": {(-1, 0), (1, 0)}, # up, down
    "F": {(0, 1), (1, 0)}, # right, down
    "J": {(-1, 0), (0, -1)}, # up, left
    "L": {(-1, 0), (0, 1)}, # up, right
    "-": {(0, -1), (0, 1)} # left, right
}

# now, note that we can uniquely specify a node if its `connected` set has exactly 2 elements, or if its `blocked` set has exactly 2 elements.

counter = 0
while to_visit:
    counter += 1
    coords = to_visit.popleft()
    r, c = coords
    print(f"now visiting {coords}")
    classified_neighbors = classify_neighbors(coords)
    print(f"{classified_neighbors = }")
    if counter == 15:
        break
    print(f"{coords=} and {len(classified_neighbors['connected'])} neighbors are classified")
    if len(classified_neighbors["connected"]) == 2:
        print("woohoo, exactly 2 neighbors are connected")
        for trace, answer_set in answers.items():
            if classified_neighbors["connected"] == answer_set:
                lines[r][c] = trace
            print(10 * "=")
            for line in lines:
                print(line)
            print(10 * "=")
    elif len(classified_neighbors["blocked"]) == 2:
        print("woohoo, exactly 2 neighbors are blocked")
        for trace, answer_set in answers.items():
            # in this case, both non-blocked directions must in fact be connected.
            if (classified_neighbors["connected"] | classified_neighbors["unknown"]) == answer_set:
                lines[r][c] = trace
        print(10 * "=")
        for line in lines:
            print(line)
        print(10 * "=")
    else:
        to_visit.append(coords)





exit(0)




finished = False
while finished is False:
    # track whether we've found any unspecified nodes (towards determining if we're finished).
    any_unspecified = False
    for r, line in enumerate(lines):
        for c, char in enumerate(line):
            if char == ".":            
                classified_neighbors = classify_neighbors((r, c))
                if len(classified_neighbors["connected"]) == 2:
                    for trace, answer_set in answers.items():
                        if classified_neighbors["connected"] == answer_set:
                            line[c] = trace
                else:
                    any_unspecified = True
    if not any_unspecified:
        finished = True



# for line in lines:
#     print(line)