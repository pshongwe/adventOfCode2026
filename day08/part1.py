from aocd import get_data


def reverse_string(s: str) -> str:
    return s[::-1]

def main() -> None:
    data = get_data(day=8).splitlines()
    # print(data)
    seed, start, length = (line.split(": ", 1)[1] for line in data)
    start, length = int(start), int(length)
    # print(seed, start, length)
    result = seed
    step = 1
    while len(result) < start - 1 + length:
        chunk = result[step - 1 : 2 * step - 1]
        result += reverse_string(chunk)
        step += 1

    print(result[start - 1 : start - 1 + length])

if __name__ == "__main__":
    main()
