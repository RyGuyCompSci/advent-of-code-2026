import collections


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
    distances_from_edge: dict[str, int] = {}
    for other in connections:
        if len(connections[other]) < 4:
            distances_from_edge[other] = 0


    # max distance will be 1/2 the connections + 1 to account for odd #'s
    max_distance = len(connections) // 2 + 1
    for dist in range(1, max_distance):
        # check if we've hit our end condition (everything's been checked)
        if len(distances_from_edge) == len(connections):
            print(f"We've hit our break case at {dist}")
            break

        for other in connections:
            # check if we've already counted the distance for this point
            if distances_from_edge.get(other) != None:
                continue
            # check if any neighbors have dist-1 distance
            if any(distances_from_edge.get(x) == (dist - 1) for x in connections[other]):
                distances_from_edge[other] = dist
    print(list(collections.Counter(distances_from_edge).most_common(1)))


main()



            # # rule out nodes we've already visited
            # if len(connections[point]) < 4 or distances_from_edge.get(point) != None:
            #     continue
            # # set initial value for min distance
            # minimum = len(distances_from_edge)
            # others_with_values = 0
            # for i in range(4):
            #     dist = distances_from_edge.get(connections[point][i])
            #     if dist != None and dist < minimum:
            #         others_with_values += 1
            #         minimum = dist
            # if others_with_values == 0:
            #     continue
            # distances_from_edge[point] = 1 + minimum