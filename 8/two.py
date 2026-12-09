def length_after_steps(n: int, seed_len: int) -> int:
    return seed_len + n * (n + 1) // 2


def get_steps(seed_len: int, target: int) -> int:
    lo = 0
    hi = 10**10
    while hi > lo:
        mid = lo + (hi-lo) // 2
        pw_length = length_after_steps(mid, seed_len)
        if pw_length > target:
            hi = mid
        if pw_length < target:
            lo = mid + 1
        if pw_length == target:
            lo = mid
            break
    return lo


def main():
    with open("input.txt", "r") as f:
        seed = f.readline().strip().split(" ")[-1]
        start = 100000000000000 + int(f.readline().strip().split(" ")[-1])
        length = int(f.readline().strip().split(" ")[-1])
        pw = ""
        for i in range(length):
            new_start = start + i
            p = new_start
            while p > len(seed):
                new_steps = get_steps(len(seed), p)
                k = p - length_after_steps(new_steps - 1, len(seed))
                p = 2 * new_steps - k
            pw += seed[p-1]
        print(pw)


main()
