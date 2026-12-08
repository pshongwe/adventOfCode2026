from aocd import get_data


def main() -> None:
#     data = """rro??
# ?g
# ?g???
# ??r?????
# ??g?
# ??
# yy?v?o
# ???v
# b?g??
# ?y??v?or
# ????r?o
# ??
# ?????
# ?r??v?r""".splitlines()
    data = get_data(day=4).splitlines()
    # print(''.join(data))
    new_data = ''.join(data)
    res = []

    for instruction_count in range(1, len(new_data) + 1):
        instructions: list[str | None] = [None] * instruction_count
        for index, color in enumerate(new_data):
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
