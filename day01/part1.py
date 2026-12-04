from aocd import get_data


def parse_data(data: str) -> list[int]:
    return [int(line) for line in data.splitlines()]

def main() -> None:
    data = get_data(day=1)
    parsed_data = parse_data(data)
    # print(parsed_data)
    myhash = {}
    for num in parsed_data:
        if num in myhash:
            myhash[num] += 1
        else:
            myhash[num] = 1
    # print(myhash)
    myhash = sorted(myhash, key=lambda x: myhash[x], reverse=True)
    # print(myhash)
    print(myhash[0]*myhash[1]*myhash[2])

if __name__ == "__main__":
    main()
