def main():
    with open("input.txt", "r") as f:
        rows = 0
        cols = 0
        squares = 0
        forest = ""
        for line in f:
            forest = forest + line.replace("\n", "")
            rows = rows + 1
            cols = cols + 1

        # # use to make sure we don't go over
        forest_length = len(forest)
        squares = 0
        for i in range(forest_length):
            row = int(i / rows)
            next_row = (row * rows) + cols
            x = i
            if forest[x] != "#":
                continue
            for j in range(i + 1, next_row):
                y = j
                if forest[y] != "#":
                    continue
                side_length = y - x
                x2 = rows * side_length + x
                y2 = rows * side_length + y
                if x2 > forest_length or y2 > forest_length:
                    continue  # OOB
                if forest[x2] == forest[y2] and forest[x2] == "#":
                    squares = squares + 1
        print(f"Squares: {squares}")


main()
