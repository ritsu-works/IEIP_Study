"""12. Compare list mutation and reassignment after a shallow copy."""


def total_length(values: list[int], *, in_place: bool = True) -> int:
    original = [[value] for value in values]
    copy = original[:]
    for i in range(1, len(copy)):
        if in_place:
            copy[i] += copy[i - 1]  # Extend the shared inner list.
        else:
            copy[i] = copy[i] + copy[i - 1]  # Replace this entry in copy.
    return sum(len(row) for row in original)


if __name__ == "__main__":
    print(total_length([1, 2, 3, 4]))
