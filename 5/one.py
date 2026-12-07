import itertools

"""[A]"""
def append(n: int, instruction: str) -> int:
    if n == 0:
        return int(instruction[1])
    return int(str(n) + instruction[1])

"""[*A]"""
def multiply(n: int, instruction: str) -> int:
    return n * int(instruction[2])

"""[/A]"""
def divide(n: int, instruction: str) -> int:
    return n // int(instruction[2]) # int division


"""[A->B]"""
def replace_numbers(n: int, instruction: str) -> int:
    string_rep = str(n)
    char_to_find = instruction[1]
    char_to_repl = instruction[4]
    string_rep = string_rep.replace(char_to_find, char_to_repl)
    return int(string_rep)

"""[oct]"""
def octalize(n: int) -> int:
    return int(oct(n)[2:])

"""[bksp]"""
def backspace(n: int) -> int:
    if n < 10:
        return 0 # 1-9 is always 0
    str_rep = str(n)

    return int(str_rep[:-1])

def get_totals(number: int, instructions: list[str]) -> dict[str, int]:
    total = number # base case
    found = {number: 0}
    instructions_to_execute = [*list(itertools.product(instructions, repeat=1)), *list(itertools.product(instructions, repeat=2))]
    for execution in instructions_to_execute:
        inner_total = number
        for instruction in execution:
            if instruction.startswith("[*"):
                inner_total = multiply(inner_total, instruction)
                continue
            if instruction.startswith("[/"):
                inner_total = divide(inner_total, instruction)
                continue
            if instruction.startswith("[o"):
                inner_total = octalize(inner_total)
                continue
            if instruction.startswith("[b"):
                inner_total = backspace(inner_total)
                continue
            if instruction[2] == "-":
                inner_total = replace_numbers(inner_total, instruction)
                continue
            # base case, it's just a number
            inner_total = append(inner_total, instruction)
        if found.get(inner_total) != None:
            continue
        print(number, execution, inner_total)
        found.setdefault(inner_total, 0)

        total += inner_total
    return found



def main():
    total = 0
    with open("input.txt", "r") as f:
        instructions = f.readline().strip().split(" ")
        # we should split out the numbers because every number other than zero must start with a number
        numbers = [int(x[1]) for x in instructions if len(x) == 3]
        # we should also add the sum of inputs that change 0, such as [0->1]
        for i in instructions:
            if i.startswith("[0->"):
                numbers.append(int(i[4]))
        found = {}
        for n in numbers:
            found = found | get_totals(n, instructions)
        print(sum(list(found.keys())))
    # print(total)



main()