from collections import deque

with open("inputs/10.txt", "r") as f:
    text = f.read()

regions = text.split("\n\n")

# this is a list of 5 regions.
# each has the same number of robots as shelters, which are respectively (per region): 4, 12, 5, 3, 2.
# from visual inspection of the input, it appears that the robots are all fully separated by crystals, so we can move each robot independently. whew!!

def solve_1(region):
    # this is a list of strings, but we can doubly-index into it just as we would a list of lists.
    grid = region.split("\n")
    height = len(grid)
    width = len(grid[0])
    # throughout, everything is just identified by its coordinates.
    robots = set()
    shelters = set()
    for i, line in enumerate(grid):
        for j, char in enumerate(line):
            if grid[i][j] == "@":
                robots.add((i, j))
            elif grid[i][j] == "S":
                shelters.add((i, j))
    # print(f"{robots = }")
    # print(f"{shelters = }")
    total_num_steps = 0
    for i_robot, robot in enumerate(robots):
        r = robot[0]
        c = robot[1]
        # do BFS, to guarantee a minimum number of steps.
            # this is accomplished with a double-ended queue, since we visit all nodes of distance `D` before visiting any of distance `D + 1` (or greater).
        # track tuples of coordinates and the number of steps it took to get there.
        to_visit = deque([((r, c), 0)])
        visited = set() # we don't want to backtrack, since that would entail an explosion in combinatorial complexity.
        found_shelter = False # to break from the `while` loop
        max_num_steps_visited = 0
        while True:
            coords, num_steps = to_visit.popleft()
            if num_steps > max_num_steps_visited:
                max_num_steps_visited = num_steps
                # print(f"now visiting nodes that are {num_steps} away.")
            visited.add(coords)
            r, c = coords
            possible_neighbors = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
            for r_neigh, c_neigh in possible_neighbors:
                # check that it's an actual neighbor, i.e. it's on the grid.
                if (0 <= r_neigh < height) and (0 <= c_neigh < width):
                    char = grid[r_neigh][c_neigh]
                    num_steps_neigh = num_steps + 1
                    if char == "S":
                        found_shelter = True
                        # print(f"found shelter for robot {i_robot+1}/{len(robots)}!\n\tnumber of steps is: {num_steps_neigh}")
                        total_num_steps += num_steps_neigh
                        break # from the `for` loop
                    elif char == "." and (r_neigh, c_neigh) not in visited:
                        to_visit.append(((r_neigh, c_neigh), num_steps_neigh)) # on the right
                    # don't visit "@" of course, and don't visit "#" either.
            if found_shelter is True:
                break # from the `while` loop
    return total_num_steps

solutions_1 = []
for region in regions:
    solutions_1.append(solve_1(region))

output_1 = 1
for solution in solutions_1:
    output_1 *= solution

print(f"{output_1 = }")

#####

# now, of course tie all of the robots' movements together.
# the `visited` set now tracks tuples of positions for _all_ robots simultaneously.

def solve_2(region):
    grid = region.split("\n")
    height = len(grid)
    width = len(grid[0])
    # this time let's track the robots as a tuple of tuples (for comparisons), but initialize as a list first.
    robots = []
    shelters = set()
    for i, line in enumerate(grid):
        for j, char in enumerate(line):
            if grid[i][j] == "@":
                robots.append((i, j))
            elif grid[i][j] == "S":
                shelters.add((i, j))
    robots = tuple(robots)
    total_num_steps = 0
    # again do BFS.
    to_visit = deque([(robots, 0)])
    visited = set()
    legal_positions = {"@", ".", "S"}
    max_num_steps_visited = 0
    while True:
        coords_tuple, num_steps = to_visit.popleft()
        if num_steps > max_num_steps_visited:
            max_num_steps_visited = num_steps
            print(f"now trying instructions of length: {num_steps}\n\t{len(to_visit) = }")
        num_steps_new = num_steps + 1
        visited.add(coords_tuple)
        possible_new_coords_tuple_list = []
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            # add `(dr, dc)` to each robot if it's legal, then check if we've already visited that tuple of coordinates.
            new_coords_list = []
            for r, c in coords_tuple:
                r_new = r + dr
                c_new = c + dc
                if (0 <= r_new < height) and (0 <= c_new < width) and grid[r_new][c_new] != "#":
                    new_coords_list.append((r_new, c_new))
                else:
                    new_coords_list.append((r, c))
            new_coords_tuple = tuple(new_coords_list)
            if new_coords_tuple in visited:
                continue # to the next pass through the `for` loop
            elif all(grid[r][c] == "S" for r, c in new_coords_tuple):
                return num_steps_new
            else:
                to_visit.append((new_coords_tuple, num_steps_new))

output_2 = 1
for i, region in enumerate(regions):
    print(f"now computing `solve_2` for region {i+1}/{len(regions)}")
    answer = solve_2(region)
    print(f"{answer = }")
    output_2 *= answer

print(f"{output_2 = }")