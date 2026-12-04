def trim_wildcards(line: str) -> str:
    start = 0
    end = len(line)
    while start < end and line[start] == "?":
        start = start + 1
    while end > 0 and line[end-1] == "?":
        end = end - 1
    return line[start:end]


def compare_strings(a: str, b: str) -> bool:
    len_a = len(a)
    len_b = len(b)
    min_length = min(len_a, len_b)
    for i in range(min_length):
        # assume wildcards are matches
        if a[i] == "?" or b[i] == "?":
            continue
        if a[i] != b[i]:
            return False
    return True


def split_into_chunks(text: str, size: int) -> list[str]:
    return [text[i: i + size] for i in range(0, len(text), size)]


def do_splits_match(splits: list[str]) -> bool:
    for i in range(len(splits)):
        for j in range(i+1, len(splits)):
            if compare_strings(splits[i], splits[j]) == False:
                return False
    return True

def get_score(line: str) -> int:
    # We can trim the starting and ending '?''s, since we can assume any pattern will repeat from that point
    line = trim_wildcards(line)

    # base case, all or all but one characters are '?'
    # If all characters are '?', then it can just be one
    # if it's 'r?????...?', it's still just one
    # print(line)
    if len(line) <= 1:
        return 1

    for i in range(1, len(line)+1):
        if i == len(line):
            return len(line)
        splits = split_into_chunks(line, i)
        if do_splits_match(splits):
            return i

def main():
    with open("input.txt", "r") as f:
        score = sum([get_score(line.replace("\n", "")) for line in f])
        print(f"Score: {score}")


main()
