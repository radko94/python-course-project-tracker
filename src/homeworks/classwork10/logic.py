"""Solutions for classwork 10 string and formatting tasks."""

from math import pi


def swap_adjacent_characters(text: str) -> str:
    """Return text with every neighboring pair of characters swapped."""
    swapped = []
    for index in range(0, len(text) - 1, 2):
        swapped.append(text[index + 1])
        swapped.append(text[index])

    if len(text) % 2 == 1:
        swapped.append(text[-1])

    return "".join(swapped)


def replace_sequence(text: str) -> str:
    """Apply the required chained replacements to text."""
    return text.replace("s", "ab").replace("a", "bb").replace("bbb", "x")


def cut_through_last_s(text: str) -> str:
    """Return text through the last occurrence of 's', inclusive."""
    last_index = text.rfind("s")
    if last_index == -1:
        return text
    return text[: last_index + 1]


def construct_from_edges(text: str) -> str:
    """Return the first two and last two characters of text."""
    if len(text) <= 4:
        return text
    return text[:2] + text[-2:]


def count_words(sentence: str) -> int:
    """Return the number of whitespace-separated words in a sentence."""
    return len(sentence.split())


def insert_in_middle(first: str, second: str) -> str:
    """Insert or replace the middle of first with second."""
    middle = len(first) // 2
    if len(first) % 2 == 0:
        return first[:middle] + second + first[middle:]
    return first[:middle] + second + first[middle + 1 :]


def longest_word_length(sentence: str) -> int:
    """Return the length of the longest word in sentence."""
    words = sentence.split()
    if not words:
        return 0
    return max(len(word) for word in words)


def sphere_volume(radius: float) -> float:
    """Return sphere volume rounded to three decimal places."""
    if radius < 0:
        raise ValueError("radius cannot be negative")
    return round(4 / 3 * pi * radius**3, 3)


def format_octal_hex(number: int) -> str:
    """Return number in octal and hexadecimal systems on one line."""
    if number < 0:
        raise ValueError("number must be positive")
    return f"{number:o} {number:x}"


def format_with_sign(number: float) -> str:
    """Return number formatted with an explicit sign."""
    return f"{number:+g}"
