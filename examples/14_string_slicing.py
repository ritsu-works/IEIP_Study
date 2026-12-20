"""14. Reverse each word, then remove lowercase o, n and g."""

import sys


def reverse_and_filter(text: str) -> str:
    words = [word[::-1] for word in text.split()]
    joined = " ".join(words)
    return "".join(char for char in joined if char not in "ong")


if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "HumanDev"
    print(reverse_and_filter(text))
