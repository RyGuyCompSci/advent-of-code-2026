def main():
    with open("input.txt", "r") as f:
        pw = f.readline().strip().split(" ")[-1]
        start = int(f.readline().strip().split(" ")[-1])
        length = int(f.readline().strip().split(" ")[-1])
        min_length = start + length
        full_length_pw = pw
        for i in range(min_length):
            full_length_pw += full_length_pw[i:i+i+1][::-1]
            if len(full_length_pw) > min_length:
                break
        print(full_length_pw[start-1:start-1 + length])

main()
