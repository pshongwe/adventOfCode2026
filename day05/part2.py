from aocd import get_data


def press(value: int, button: str) -> int:
    if button == "oct":
        result = int(oct(value)[2:])
    elif button == "bksp":
        result = value // 10
    elif "->" in button:
        left, _, right = button.partition("->")
        if left.isdigit() and right.isdigit():
            result = int(str(value).replace(left, right))
        else:
            return -1
    elif button.startswith("*") and button[1:].isdigit():
        result = value * int(button[1:])
    elif button.startswith("/") and button[1:].isdigit():
        divisor = int(button[1:])
        if divisor == 0:
            return -1
        result = value // divisor
    elif button.isdigit():
        result = int(str(value) + button)
    else:
        return -1

    if not 0 <= result <= 9999:
        return value
    return result



def main() -> None:
    buttons = get_data(day=5).split()
    buttons = [button[1:-1] for button in buttons]

    all_values = {0}
    current_values = {0}
    while current_values:
        next_values = {
            press(value, button)
            for value in current_values
            for button in buttons
        }
        next_values = {value for value in next_values if 0 <= value <= 9999}
        next_values -= all_values
        all_values.update(next_values)
        current_values = next_values
    print(sum(all_values))

if __name__ == "__main__":
    main()
