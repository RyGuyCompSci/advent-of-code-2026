def get_index(tup: tuple[int, int], row_size) -> int:
    return row_size * tup[0] + tup[1]


def get_coordinates(index: int, row_size) -> tuple[int, int]:
    return (index // row_size, index % row_size)


def get_offsets(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (b[0] - a[0], b[1] - a[1])


def get_corners_from_offset(corner: tuple[int, int], offsets: tuple[int, int]) -> list[tuple[int, int]]:
    return [
        corner,
        (corner[0] + offsets[0], corner[1] + offsets[1]),
        (corner[0] + offsets[0] + offsets[1],
         corner[1] + offsets[1] - offsets[0]),
        (corner[0] + offsets[1], corner[1] - offsets[0])
    ]


def main():
    with open("input.txt", "r") as f:
        square_length = 0
        squares = 0
        forest = ""
        for line in f:
            forest = forest + line.replace("\n", "")
            square_length = square_length + 1
        forest_length = len(forest)
        for i in range(forest_length):
            if forest[i] != "#":
                continue
            for j in range(i + 1, forest_length):
                if forest[j] != "#":
                    continue
                i_coords = get_coordinates(i, square_length)
                j_coords = get_coordinates(j, square_length)
                offsets = get_offsets(i_coords, j_coords)
                corners = get_corners_from_offset(i_coords, offsets)
                # skip any corners with coordinates before our current i (we would have already counted them)
                if any(corner < i_coords for corner in corners):
                    continue
                # ensure all indices fall within range
                if any(not (0 <= r < square_length and 0 <= c < square_length) for r, c in corners):
                    continue
                # check if they all have "#"
                if all(forest[get_index((r, c), square_length)] == "#" for r, c in corners):
                    squares = squares + 1

        print(f"Squares: {squares}")


main()
