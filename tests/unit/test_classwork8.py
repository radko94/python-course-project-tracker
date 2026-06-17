from pathlib import Path

import pytest

from homeworks.classwork8 import (
    COURSE_BYTES_PER_MEGABYTE,
    calculate_folder_size_bytes,
    calculate_folder_size_megabytes,
    create_install_files,
    create_install_files_and_get_size,
    double_int_file,
    double_integers,
    parse_math_csv,
    parse_student_records,
    read_filenames,
    read_integers,
    reverse_file_lines,
    reverse_lines,
    save_green_plot,
    save_math_csv_plot,
    split_mixed_data_file,
    split_student_records,
    with_txt_suffix,
    write_integers,
)


class FakePlotter:
    def __init__(self) -> None:
        self.calls: list[tuple[str, object]] = []

    def figure(self) -> None:
        self.calls.append(("figure", None))

    def plot(self, x_values: list[float], y_values: list[float], color: str) -> None:
        self.calls.append(("plot", (x_values, y_values, color)))

    def savefig(self, output_path: Path) -> None:
        self.calls.append(("savefig", output_path))
        output_path.write_text("fake image", encoding="utf-8")

    def close(self) -> None:
        self.calls.append(("close", None))


def test_reverse_lines_returns_lines_in_reverse_order():
    assert reverse_lines(["first", "second", "third"]) == [
        "third",
        "second",
        "first",
    ]


def test_reverse_file_lines_writes_reversed_file(tmp_path):
    input_path = tmp_path / "string_data.txt"
    output_path = tmp_path / "string_reverse.txt"
    input_path.write_text("one\ntwo\nthree\n", encoding="utf-8")

    reverse_file_lines(input_path, output_path)

    assert output_path.read_text(encoding="utf-8") == "three\ntwo\none"


def test_reverse_file_lines_handles_empty_file(tmp_path):
    input_path = tmp_path / "string_data.txt"
    output_path = tmp_path / "string_reverse.txt"
    input_path.write_text("", encoding="utf-8")

    reverse_file_lines(input_path, output_path)

    assert output_path.read_text(encoding="utf-8") == ""


def test_double_integers_multiplies_every_number_by_two():
    assert double_integers([3, -2, 0]) == [6, -4, 0]


def test_read_integers_skips_blank_lines(tmp_path):
    input_path = tmp_path / "int_data.txt"
    input_path.write_text("1\n\n -3 \n0\n", encoding="utf-8")

    assert read_integers(input_path) == [1, -3, 0]


def test_read_integers_with_invalid_line_raises_value_error(tmp_path):
    input_path = tmp_path / "int_data.txt"
    input_path.write_text("1\nabc\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Line 2"):
        read_integers(input_path)


def test_write_integers_writes_one_number_per_line(tmp_path):
    output_path = tmp_path / "doubled_ints.txt"

    write_integers([2, 4, -6], output_path)

    assert output_path.read_text(encoding="utf-8") == "2\n4\n-6"


def test_double_int_file_reads_doubles_and_writes_output(tmp_path):
    input_path = tmp_path / "int_data.txt"
    output_path = tmp_path / "doubled_ints.txt"
    input_path.write_text("1\n-2\n5\n", encoding="utf-8")

    double_int_file(input_path, output_path)

    assert output_path.read_text(encoding="utf-8") == "2\n-4\n10"


def test_parse_student_records_returns_number_name_pairs():
    assert parse_student_records(["1 Ivan", "2 Maria Petrova"]) == [
        (1, "Ivan"),
        (2, "Maria Petrova"),
    ]


def test_parse_student_records_skips_blank_lines():
    assert parse_student_records(["", "  ", "3 Georgi"]) == [(3, "Georgi")]


def test_parse_student_records_with_missing_name_raises_value_error():
    with pytest.raises(ValueError, match="number and a name"):
        parse_student_records(["12"])


def test_parse_student_records_with_invalid_number_raises_value_error():
    with pytest.raises(ValueError, match="invalid student number"):
        parse_student_records(["A12 Ivan"])


def test_split_student_records_returns_separate_lists():
    assert split_student_records([(1, "Ivan"), (2, "Maria")]) == (
        [1, 2],
        ["Ivan", "Maria"],
    )


def test_split_mixed_data_file_writes_numbers_and_names(tmp_path):
    input_path = tmp_path / "mixed_data.txt"
    numbers_path = tmp_path / "numbers.txt"
    names_path = tmp_path / "names.txt"
    input_path.write_text("1 Ivan\n2 Maria\n", encoding="utf-8")

    split_mixed_data_file(input_path, numbers_path, names_path)

    assert numbers_path.read_text(encoding="utf-8") == "1\n2"
    assert names_path.read_text(encoding="utf-8") == "Ivan\nMaria"


def test_parse_math_csv_returns_x_and_y_lists(tmp_path):
    input_path = tmp_path / "math_data.csv"
    input_path.write_text("1,2\n3.5,4.25\n\n-1,0\n", encoding="utf-8")

    assert parse_math_csv(input_path) == ([1.0, 3.5, -1.0], [2.0, 4.25, 0.0])


def test_parse_math_csv_with_wrong_column_count_raises_value_error(tmp_path):
    input_path = tmp_path / "math_data.csv"
    input_path.write_text("1,2,3\n", encoding="utf-8")

    with pytest.raises(ValueError, match="exactly two numbers"):
        parse_math_csv(input_path)


def test_parse_math_csv_with_invalid_number_raises_value_error(tmp_path):
    input_path = tmp_path / "math_data.csv"
    input_path.write_text("1,abc\n", encoding="utf-8")

    with pytest.raises(ValueError, match="invalid numeric data"):
        parse_math_csv(input_path)


def test_save_green_plot_uses_green_color_and_writes_output(tmp_path):
    plotter = FakePlotter()
    output_path = tmp_path / "plot.png"

    result = save_green_plot([1.0, 2.0], [3.0, 4.0], output_path, plotter=plotter)

    assert result == output_path
    assert output_path.read_text(encoding="utf-8") == "fake image"
    assert plotter.calls == [
        ("figure", None),
        ("plot", ([1.0, 2.0], [3.0, 4.0], "green")),
        ("savefig", output_path),
        ("close", None),
    ]


def test_save_green_plot_requires_equal_list_lengths(tmp_path):
    with pytest.raises(ValueError, match="same length"):
        save_green_plot(
            [1.0],
            [2.0, 3.0],
            tmp_path / "plot.png",
            plotter=FakePlotter(),
        )


def test_save_math_csv_plot_parses_csv_and_saves_plot(tmp_path):
    input_path = tmp_path / "math_data.csv"
    output_path = tmp_path / "plot.png"
    plotter = FakePlotter()
    input_path.write_text("1,2\n3,4\n", encoding="utf-8")

    save_math_csv_plot(input_path, output_path, plotter=plotter)

    assert ("plot", ([1.0, 3.0], [2.0, 4.0], "green")) in plotter.calls
    assert output_path.exists()


def test_read_filenames_skips_blank_lines(tmp_path):
    input_path = tmp_path / "filenames.txt"
    input_path.write_text("alpha\n\n beta \n", encoding="utf-8")

    assert read_filenames(input_path) == ["alpha", "beta"]


@pytest.mark.parametrize(
    ("filename", "expected"),
    [
        ("alpha", "alpha.txt"),
        ("beta.txt", "beta.txt"),
        ("../unsafe", "unsafe.txt"),
    ],
)
def test_with_txt_suffix_returns_safe_txt_filename(filename: str, expected: str):
    assert with_txt_suffix(filename) == expected


def test_create_install_files_creates_txt_files_in_install_dir(tmp_path):
    filenames_path = tmp_path / "filenames.txt"
    install_dir = tmp_path / "install"
    filenames_path.write_text("alpha\nbeta.txt\n../unsafe\n", encoding="utf-8")

    created_files = create_install_files(filenames_path, install_dir)

    assert created_files == [
        install_dir / "alpha.txt",
        install_dir / "beta.txt",
        install_dir / "unsafe.txt",
    ]
    assert sorted(path.name for path in install_dir.iterdir()) == [
        "alpha.txt",
        "beta.txt",
        "unsafe.txt",
    ]


def test_calculate_folder_size_counts_files_recursively(tmp_path):
    folder_path = tmp_path / "install"
    nested_path = folder_path / "nested"
    nested_path.mkdir(parents=True)
    (folder_path / "one.txt").write_text("abcd", encoding="utf-8")
    (nested_path / "two.txt").write_text("ef", encoding="utf-8")

    assert calculate_folder_size_bytes(folder_path) == 6
    assert calculate_folder_size_megabytes(folder_path) == 6 / COURSE_BYTES_PER_MEGABYTE


def test_create_install_files_and_get_size_returns_created_folder_size(tmp_path):
    filenames_path = tmp_path / "filenames.txt"
    install_dir = tmp_path / "install"
    filenames_path.write_text("alpha\n", encoding="utf-8")

    size = create_install_files_and_get_size(filenames_path, install_dir)

    assert size == 0
    assert (install_dir / "alpha.txt").exists()
