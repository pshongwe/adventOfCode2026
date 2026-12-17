from math import isqrt

from aocd import get_data

ADD_IT = 100_000_000_000_000


def character_at(seed: str, index: int) -> str:
    seed_length = len(seed)
    while index >= seed_length:
        offset = index - seed_length
        step = (isqrt(8 * offset + 1) + 1) // 2
        previous_length = seed_length + (step - 1) * step // 2
        index = 2 * step - 2 - (index - previous_length)
    return seed[index]


def main() -> None:
    data = get_data(day=8).splitlines()
    # print(data)
    seed, start, length = (line.split(": ", 1)[1] for line in data)
    start, length = int(start), int(length)
    # print(seed, start, length)
    start += ADD_IT
    password = "".join(
        character_at(seed, index)
        for index in range(start - 1, start - 1 + length)
    )
    print(password)


if __name__ == "__main__":
    main()
