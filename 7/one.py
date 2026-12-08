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
    found_shovel = False
    while not found_shovel:
        for line in lines:
            splits = line.split(" ")
            if not found_shovel and splits[0] == "SHOVEL":
                a = coordinates.get(splits[3])
                b = coordinates.get(splits[5])
                if a != None and b != None:
                    shovel_loc = get_between_points(a, b)
                    print(f"{shovel_loc[0]},{shovel_loc[1]}")
                    found_shovel = True
            if coordinates.get(splits[0]):
                continue # we already have these coordinates
            if splits[3] == "from": # relative
                point = splits[0]
                if coordinates.get(point) != None:
                    continue # already processed
                target = splits[-1]
                target_coordinates = coordinates.get(target)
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
        if found_shovel:
            break

main()
