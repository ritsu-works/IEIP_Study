"""11. Trace a negative slice from the last element."""


def every_other_from_end(values: list[int]) -> list[int]:
    return values[::-2]


if __name__ == "__main__":
    for value in every_other_from_end(list(range(10))):
        print(value, end="A")
    print()
