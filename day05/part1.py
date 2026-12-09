from aocd import get_data


def press(value: int, button: str) -> int:
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return value // 10
    if "->" in button:
        left, _, right = button.partition("->")
        if left.isdigit() and right.isdigit():
            return int(str(value).replace(left, right))
    if button.startswith("*") and button[1:].isdigit():
        return value * int(button[1:])
    if button.startswith("/") and button[1:].isdigit():
        divisor = int(button[1:])
        return value // divisor
    if button.isdigit():
        return int(str(value) + button)
    return -1



def main() -> None:
    buttons = get_data(day=5).split()
    buttons = [button[1:-1] for button in buttons]

    all_values = {0}
    current_values = {0}
    for _ in range(3):
        current_values = {press(value, button) for value in current_values for button in buttons}
        all_values.update(current_values)
    print(sum(all_values))

if __name__ == "__main__":
    main()
