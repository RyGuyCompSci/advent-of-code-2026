from collections import defaultdict

def get_between_points(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)


def get_relative_point(offset: tuple[int, int], point: tuple[int, int]) -> tuple[int, int]:
    return (point[0] + offset[0], point[1] + offset[1])


def parse_relative_coordinates(coords: str) -> tuple[int, int]:
    splits = coords.split(",")
    return (int(splits[0]), int(splits[1]))

def main():
    coordinates = {}
    lines = []
    # save lines
    with open("input.txt", "r") as f:
        for line in f:
            lines.append(line.strip())


    # pre-load known coordinates
    starters = []
    for line in lines:
        words = line.split(" ")
        starters.append(words[0])
        if words[2] == "at": # exact coordinates
            point = words[0]
            if coordinates.get(point) != None:
                continue # already processed
            loc = words[-1]
            x = int(loc.split(",")[0])
            y = int(loc.split(",")[1])
            coordinates.setdefault(point, (x, y))
    starters = set(starters)

    Point = tuple[int, int]
    # name -> list of (kind, needs, offset)
    rules: dict[str, list[tuple[str, list[str], Point | None]]] = defaultdict(list)

    for line in lines:
        words = line.split(" ")
        name = words[0]
        if words[3] == "from":
            offset = parse_relative_coordinates(words[2])
            ref = words[4]
            rules[name].append(("from_left", [ref], offset))
            rules[ref].append(("from_right", [name], offset))
        elif words[2] == "between":
            a, b = words[3], words[5]
            rules[name].append(("mid", [a, b], None))
            rules[a].append(("end", [name, b], None))
            rules[b].append(("end", [name, a], None))
    name_stack = ["X"]
    stack = [("X", 0)]
    while stack:
        print(stack)
        name, i = stack[-1]
        if name in coordinates:
            stack.pop()
            continue

        if i >= len(rules[name]):
            stack.pop()
            continue

        kind, needs, offset = rules[name][i]
        unknown_names = [n for n in needs if n not in coordinates and n not in name_stack]

        if not unknown_names:
            # compute value
            stack.pop()
        else:
            name_stack.append(unknown_names[0])
            stack.append((unknown_names[0], 0))


main()
