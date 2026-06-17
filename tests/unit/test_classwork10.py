import pytest

from homeworks.classwork10 import (
    construct_from_edges,
    count_words,
    cut_through_last_s,
    format_octal_hex,
    format_with_sign,
    insert_in_middle,
    longest_word_length,
    replace_sequence,
    sphere_volume,
    swap_adjacent_characters,
)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("abcdef", "badcfe"),
        ("abcde", "badce"),
        ("a", "a"),
        ("", ""),
    ],
)
def test_swap_adjacent_characters_swaps_pairs(text: str, expected: str):
    assert swap_adjacent_characters(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("sbsass", "xxxxx"),
        ("hello", "hello"),
        ("sass", "xxxbb"),
    ],
)
def test_replace_sequence_applies_required_replacements(text: str, expected: str):
    assert replace_sequence(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("absmnklsoksjifk", "absmnklsoks"),
        ("abc", "abc"),
        ("ends", "ends"),
    ],
)
def test_cut_through_last_s_returns_prefix_through_last_s(text: str, expected: str):
    assert cut_through_last_s(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("intelligence", "ince"),
        ("abcd", "abcd"),
        ("abc", "abc"),
        ("", ""),
    ],
)
def test_construct_from_edges_uses_first_two_and_last_two(text: str, expected: str):
    assert construct_from_edges(text) == expected


@pytest.mark.parametrize(
    ("sentence", "expected"),
    [
        ("one two three", 3),
        ("  one   two  ", 2),
        ("", 0),
    ],
)
def test_count_words_counts_whitespace_separated_words(sentence: str, expected: int):
    assert count_words(sentence) == expected


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ("hello", "never", "heneverlo"),
        ("abcd", "XX", "abXXcd"),
        ("a", "bc", "bc"),
    ],
)
def test_insert_in_middle_inserts_or_replaces_middle(first: str, second: str, expected: str):
    assert insert_in_middle(first, second) == expected


@pytest.mark.parametrize(
    ("sentence", "expected"),
    [
        ("short longest mid", 7),
        ("", 0),
        ("same size", 4),
    ],
)
def test_longest_word_length_returns_longest_word_size(sentence: str, expected: int):
    assert longest_word_length(sentence) == expected


@pytest.mark.parametrize(
    ("radius", "expected"),
    [
        (0, 0),
        (1, 4.189),
        (2.5, 65.45),
    ],
)
def test_sphere_volume_returns_volume_rounded_to_three(radius: float, expected: float):
    assert sphere_volume(radius) == expected


def test_sphere_volume_with_negative_radius_raises_value_error():
    with pytest.raises(ValueError, match="radius"):
        sphere_volume(-1)


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (10, "12 a"),
        (255, "377 ff"),
        (0, "0 0"),
    ],
)
def test_format_octal_hex_returns_both_representations(number: int, expected: str):
    assert format_octal_hex(number) == expected


def test_format_octal_hex_with_negative_number_raises_value_error():
    with pytest.raises(ValueError, match="positive"):
        format_octal_hex(-1)


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (2, "+2"),
        (-2, "-2"),
        (0, "+0"),
        (2.5, "+2.5"),
    ],
)
def test_format_with_sign_returns_number_with_explicit_sign(number: float, expected: str):
    assert format_with_sign(number) == expected
