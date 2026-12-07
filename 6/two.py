import collections
import math


def get_offset(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] - b[0], a[1] - b[1])


def main():
    connections: dict[str, list[str]] = {}
    with open("input.txt", "r") as f:
        for line in f:
            point = line.strip().split("-")[0]
            connections.setdefault(point, [])
            others = [x for x in line.strip().split("-")[1].split(",")]
            for other in others:
                if any(x == other for x in connections[point]):
                    continue
                connections[point].append(other)
            for other in connections[point]:
                connections.setdefault(other, [])
                # skip adding duplicate num references to point
                if any(x == point for x in connections.get(other)):
                    continue
                connections[other].append(point)
    corners = [x for x in connections.keys() if len(connections.get(x)) == 2]
    side_length = math.isqrt(len(connections))
    selected_corner = corners[0]
    grid = {(0, 0): selected_corner, (0, 1): connections.get(
        selected_corner)[0], (1, 0): connections.get(selected_corner)[1]}

    # fill first row
    for x in range(1, side_length-1):
        current_light = grid.get((x, 0))
        possible_lights = connections.get(current_light)
        possible_lights = [light for light in possible_lights if len(
            connections.get(light)) != 4]
        previous_light = grid.get((x - 1, 0))
        possible_lights = [
            light for light in possible_lights if light != previous_light]
        grid.setdefault((x + 1, 0), possible_lights[0])

    # fill first column
    for y in range(1, side_length-1):
        current_light = grid.get((0, y))
        possible_lights = connections.get(current_light)
        possible_lights = [light for light in possible_lights if len(
            connections.get(light)) != 4]
        previous_light = grid.get((0, y-1))
        possible_lights = [
            light for light in possible_lights if light != previous_light]
        grid.setdefault((0, y+1), possible_lights[0])

    for y in range(1, side_length):
        for x in range(1, side_length):
            light_above = grid.get((x, y-1))
            light_left = grid.get((x-1, y))
            light_diagonal = grid.get((x-1, y-1))
            lights = [*connections.get(light_above),
                      *connections.get(light_left)]
            lights = [x for x in lights if x != light_diagonal]
            counted_lights = collections.Counter(lights)
            grid[(x, y)] = counted_lights.most_common(1)[0][0]

    projected_one = (47, 30)
    projected_two = (29, 59)
    projected_three = (56, 35)
    projected_target = (-1, -1)
    one = two = three = target = (-1, -1)

    for key in grid.keys():
        if grid.get(key) == "1":
            one = key
        if grid.get(key) == "2":
            two = key
        if grid.get(key) == "3":
            three = key
        if grid.get(key) == "2026":
            target = key

    offsets = []
    orientations = [
        lambda p: (-p[0], -p[1]),
        lambda p: (-p[0], p[1]),
        lambda p: (-p[1], -p[0]),
        lambda p: (-p[1], p[0]),
        lambda p: (p[0], -p[1]),
        lambda p: (p[0], p[1]),
        lambda p: (p[1], -p[0]),
        lambda p: (p[1], p[0]),
    ]

    lights = [
        (one, projected_one),
        (two, projected_two),
        (three, projected_three),
    ]

    for orientation in orientations:
        shifts = {
            get_offset(projected, orientation(actual))
            for actual, projected in lights
        }
        if len(shifts) == 1:
            shift = shifts.pop()
            moved = orientation(target)
            print((moved[0] + shift[0], moved[1] + shift[1]))


main()
