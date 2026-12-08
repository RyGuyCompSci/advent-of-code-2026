def get_between_points(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)


def get_relative_point(offset: tuple[int, int], point: tuple[int, int]) -> tuple[int, int]:
    return (point[0] + offset[0], point[1] + offset[1])


def parse_relative_coordinates(coords: str) -> tuple[int, int]:
    splits = coords.split(",")
    return (int(splits[0]), int(splits[1]))

def main():
    coordinates = {}
    shovel = None
    lines = []
    # save lines
    with open("input.txt", "r") as f:
        for line in f:
            lines.append(line.strip())

    # pre-load known coordinates
    for line in lines:
        splits = line.split(" ")
        if splits[2] == "at": # exact coordinates
            point = splits[0]
            if coordinates.get(point) != None:
                continue # already processed
            loc = splits[-1]
            x = int(loc.split(",")[0])
            y = int(loc.split(",")[1])
            coordinates.setdefault(point, (x, y))

    # keep iterating over the lines until we have
    found_it = False
    target = "X"
    target_stack = [target] # use as a stack
    while True:
        # base case, we've found the goal
        if coordinates.get(target) != None:
            print(coordinates.get(target))
            break

        for line in lines:
            if len(target_stack) == 0:
                break

            current_target = target_stack[-1]
            if coordinates.get(current_target) != None:
                target_stack.pop()

            splits = line.split(" ")

            if splits[0] == current_target: # current target
                if splits[3] == "from":
                    a = splits[4]
                    if coordinates.get(a) == None and a not in target_stack:
                        target_stack.append(a)
                if splits[2] == "between":
                    a = splits[3]
                    b = splits[5]
                    if coordinates.get(a) == None and a not in target_stack:
                        target_stack.append(a) # add between A
                    if coordinates.get(b) == None and b not in target_stack:
                        target_stack.append(b) # add between B
            elif splits[-3] == current_target: # "between"
                a = splits[0]
                b = splits[-1]
                if coordinates.get(a) == None and a not in target_stack:
                    target_stack.append(a)
                if coordinates.get(b) == None and b not in target_stack:
                    target_stack.append(b) # add other "between" point
            elif splits[-1] == target_stack[-1]: # "from"
                if coordinates.get(splits[0]) == None and splits[0] not in target_stack:
                    target_stack.append(splits[0])

            if splits[3] == "from": # relative
                point = splits[0]
                if coordinates.get(point) != None:
                    continue # already processed
                relative = splits[-1]
                target_coordinates = coordinates.get(relative)
                if target_coordinates != None:
                    loc = parse_relative_coordinates(splits[2])
                    coordinates.setdefault(point, get_relative_point(loc, target_coordinates))
            if splits[2] == "between": # halfway between two points
                point = splits[0]
                if coordinates.get(point) != None:
                    continue # already processed
                a = coordinates.get(splits[3])
                b = coordinates.get(splits[5])
                if a != None and b != None:
                    coordinates.setdefault(splits[0], get_between_points(a, b))
        if found_it:
            break

main()
