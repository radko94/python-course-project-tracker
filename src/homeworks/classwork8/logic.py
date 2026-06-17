"""File handling solutions for classwork 8."""

import csv
import importlib
from pathlib import Path
from typing import Protocol


COURSE_BYTES_PER_MEGABYTE = 1024


class Plotter(Protocol):
    """Small protocol used to test plotting without requiring matplotlib."""

    def figure(self) -> object: ...

    def plot(
        self,
        x_values: list[float],
        y_values: list[float],
        color: str,
    ) -> object: ...

    def savefig(self, output_path: Path) -> object: ...

    def close(self) -> object: ...


def reverse_lines(lines: list[str]) -> list[str]:
    """Return the input lines in reversed order."""
    return list(reversed(lines))


def reverse_file_lines(input_path: Path, output_path: Path) -> None:
    """Read text lines from input_path and write them reversed to output_path."""
    lines = input_path.read_text(encoding="utf-8").splitlines()
    output_path.write_text("\n".join(reverse_lines(lines)), encoding="utf-8")


def double_integers(numbers: list[int]) -> list[int]:
    """Return all integers multiplied by two."""
    return [number * 2 for number in numbers]


def read_integers(input_path: Path) -> list[int]:
    """Read one integer per non-empty line from a UTF-8 text file."""
    numbers: list[int] = []
    for line_number, line in enumerate(
        input_path.read_text(encoding="utf-8").splitlines(),
        start=1,
    ):
        value = line.strip()
        if not value:
            continue
        try:
            numbers.append(int(value))
        except ValueError as exc:
            raise ValueError(
                f"Line {line_number} does not contain an integer: {value}",
            ) from exc
    return numbers


def write_integers(numbers: list[int], output_path: Path) -> None:
    """Write one integer per line to a UTF-8 text file."""
    output_path.write_text("\n".join(str(number) for number in numbers), encoding="utf-8")


def double_int_file(input_path: Path, output_path: Path) -> None:
    """Read integers from input_path, double them, and write output_path."""
    write_integers(double_integers(read_integers(input_path)), output_path)


def parse_student_records(lines: list[str]) -> list[tuple[int, str]]:
    """Parse lines containing a student number followed by a student name."""
    records: list[tuple[int, str]] = []
    for line_number, line in enumerate(lines, start=1):
        value = line.strip()
        if not value:
            continue

        parts = value.split(maxsplit=1)
        if len(parts) != 2:
            raise ValueError(f"Line {line_number} must contain a number and a name")

        number_text, name = parts
        try:
            number = int(number_text)
        except ValueError as exc:
            raise ValueError(
                f"Line {line_number} has an invalid student number: {number_text}",
            ) from exc

        records.append((number, name.strip()))
    return records


def split_student_records(records: list[tuple[int, str]]) -> tuple[list[int], list[str]]:
    """Split student records into separate number and name lists."""
    numbers = [number for number, _ in records]
    names = [name for _, name in records]
    return numbers, names


def split_mixed_data_file(input_path: Path, numbers_path: Path, names_path: Path) -> None:
    """Create numbers.txt and names.txt from mixed student data."""
    records = parse_student_records(input_path.read_text(encoding="utf-8").splitlines())
    numbers, names = split_student_records(records)

    numbers_path.write_text(
        "\n".join(str(number) for number in numbers),
        encoding="utf-8",
    )
    names_path.write_text("\n".join(names), encoding="utf-8")


def parse_math_csv(input_path: Path) -> tuple[list[float], list[float]]:
    """Read CSV pairs and return x and y values for plotting."""
    x_values: list[float] = []
    y_values: list[float] = []

    with input_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        for row_number, row in enumerate(reader, start=1):
            if not row or all(not item.strip() for item in row):
                continue
            if len(row) != 2:
                raise ValueError(f"Row {row_number} must contain exactly two numbers")

            try:
                x_value = float(row[0].strip())
                y_value = float(row[1].strip())
            except ValueError as exc:
                raise ValueError(f"Row {row_number} contains invalid numeric data") from exc

            x_values.append(x_value)
            y_values.append(y_value)

    return x_values, y_values


def save_green_plot(
    x_values: list[float],
    y_values: list[float],
    output_path: Path,
    plotter: Plotter | None = None,
) -> Path:
    """Save a green line plot and return the generated image path."""
    if len(x_values) != len(y_values):
        raise ValueError("x_values and y_values must have the same length")

    active_plotter = plotter
    if active_plotter is None:
        try:
            active_plotter = importlib.import_module("matplotlib.pyplot")
        except ImportError as exc:
            raise RuntimeError("matplotlib is required to save a plot") from exc

    active_plotter.figure()
    active_plotter.plot(x_values, y_values, color="green")
    active_plotter.savefig(output_path)
    active_plotter.close()
    return output_path


def save_math_csv_plot(
    input_path: Path,
    output_path: Path,
    plotter: Plotter | None = None,
) -> Path:
    """Parse math_data.csv and save its graph as a green plot."""
    x_values, y_values = parse_math_csv(input_path)
    return save_green_plot(x_values, y_values, output_path, plotter=plotter)


def read_filenames(input_path: Path) -> list[str]:
    """Read non-empty file names from a UTF-8 text file."""
    return [
        line.strip()
        for line in input_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def with_txt_suffix(filename: str) -> str:
    """Return a safe file name with a .txt suffix."""
    safe_name = Path(filename).name
    if safe_name.endswith(".txt"):
        return safe_name
    return f"{safe_name}.txt"


def create_install_files(filenames_path: Path, install_dir: Path) -> list[Path]:
    """Create an install directory and empty .txt files listed in filenames_path."""
    install_dir.mkdir(parents=True, exist_ok=True)
    created_files: list[Path] = []

    for filename in read_filenames(filenames_path):
        file_path = install_dir / with_txt_suffix(filename)
        file_path.write_text("", encoding="utf-8")
        created_files.append(file_path)

    return created_files


def calculate_folder_size_bytes(folder_path: Path) -> int:
    """Return the total size of all files inside folder_path, recursively."""
    return sum(path.stat().st_size for path in folder_path.rglob("*") if path.is_file())


def calculate_folder_size_megabytes(folder_path: Path) -> float:
    """Return folder size using the course simplification 1 MB = 1024 B."""
    return calculate_folder_size_bytes(folder_path) / COURSE_BYTES_PER_MEGABYTE


def create_install_files_and_get_size(filenames_path: Path, install_dir: Path) -> float:
    """Create install files and return the install folder size in course MB."""
    create_install_files(filenames_path, install_dir)
    return calculate_folder_size_megabytes(install_dir)
