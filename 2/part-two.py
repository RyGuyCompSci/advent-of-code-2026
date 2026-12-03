# create maps for each color
letter_maps = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}

def traverse_path(path: str, starting_char) -> int:
    sum = 0
    current_char = starting_char
    for p in path:
        sum = sum + letter_maps[current_char][p]
        current_char = p
    return sum


"""
This works, but I was operating under the assumpton that there was a minimum look-ahead of 6.
When I corrected for that to look at the full string, I realized that there was a simple order of "rvbgyo" that was optimal.
"""
def old_maximize_path(path, starting_char) -> str:
    current_char = starting_char
    for i in range(len(path)):
        current_max = -1
        current_max_index = -1
        for j in range(i, len(path)):
            lookahead_char = path[j]
            lookahead_cost = letter_maps[current_char][lookahead_char]
            if lookahead_cost > current_max:
                current_max = lookahead_cost
                current_max_index = j
            if lookahead_cost == 6: # max value, small optimization
                break
        # shift found value up to the front
        path = path[:i] + path[current_max_index] + path[i:current_max_index] + path[current_max_index + 1:]
        current_char = path[i]
    return path


def maximize_path(path: str) -> str:
    counts = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
    for p in path:
        counts[p] = counts[p] + 1
    return f"{'r' * counts['r']}{'v' * counts['v']}{'b' * counts['b']}{'g' * counts['g']}{'y' * counts['y']}{'o' * counts['o']}"


def main():
    with open("input.txt", "r") as f:
        path = f.readline().replace("\n", "")
        path = maximize_path(path)
        path_length = traverse_path(path, "r")
        print(path_length)
        f.close()

main()
