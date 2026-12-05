from aocd import get_data


def main() -> None:
#     data = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???""".splitlines()
    data = get_data(day=4).splitlines()
    # print(data)
    res = []
    for line in data:
        for instruction_count in range(1, len(line) + 1):
            instructions: list[str | None] = [None] * instruction_count
            for index, color in enumerate(line):
                if color == "?":
                    continue
                instruction_index = index % instruction_count
                if (
                    instructions[instruction_index] is not None
                    and instructions[instruction_index] != color
                ):
                    break
                instructions[instruction_index] = color
            else:
                res.append(instruction_count)
                break
    # print(res)
    print(sum(res))


if __name__ == "__main__":
    main()
