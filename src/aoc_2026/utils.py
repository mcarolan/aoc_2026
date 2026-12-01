def read_input_lines(path: str) -> list[str]:
    with open(path, "r") as f:
        return f.readlines()


def read_input_numbers(path: str) -> list[int]:
    return list(map(int, read_input_lines(path)))
