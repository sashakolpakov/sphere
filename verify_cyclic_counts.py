"""Compare prescribed-action columns against the Schreier and Regina tables."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import subprocess


DIRECT = Path(__file__).with_name("schreier-census.tsv")
MIRRORS = Path(__file__).with_name("schreier-mirrors.tsv")
REGINA = Path(__file__).with_name("schreier-regina-results.json")


def direct_columns():
    counts = defaultdict(Counter)
    classes = Counter()
    with DIRECT.open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            n, v, order, groups, value = map(int, row.values())
            classes[n] += groups
            if value:
                counts[n][v, order] = value
    for n, column in counts.items():
        assert sum(column.values()) == 12*n*classes[n]
    return counts


def from_executable(executable, n, *arguments):
    stdout = subprocess.check_output([executable, str(n), *arguments], text=True)
    data = {}
    for line in stdout.splitlines()[1:]:
        ell, v, value = map(int, line.split())
        assert (v, ell) not in data
        data[v, ell] = value
    return data


def benchmark(data, field):
    return {(int(v), int(ell)): value
            for v, row in data["by_vertices"].items()
            for ell, value in row[field].items() if value}


def verify(executable, sizes):
    direct = direct_columns()
    regina = {data["tetrahedra"]: data for data in json.loads(REGINA.read_text())}
    direct_mirrors = defaultdict(Counter)
    with MIRRORS.open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            n, v = int(row["tetrahedra"]), int(row["vertices"])
            direct_mirrors[n][v] = 12*n*int(row["mirror_fixed_classes"])
    for n in sizes:
        rooted = {(v, ell): value for (v, ell), value in direct[n].items() if ell == 1}
        actual = rooted | from_executable(executable, n)
        assert actual == direct[n], n
        reversing = from_executable(executable, n, "--reflections")
        mirror_numerators = Counter()
        for (v, _), value in reversing.items():
            mirror_numerators[v] += value
        assert mirror_numerators == direct_mirrors[n], n
        suffix = ""
        if n in regina:
            assert actual == benchmark(regina[n], "cyclic"), n
            assert reversing == benchmark(regina[n], "reversing"), n
            if "pointed_cyclic" in regina[n]["totals"]:
                pointed_rooted = {key: key[0] * value for key, value in rooted.items()}
                pointed = pointed_rooted | from_executable(executable, n, "--vertex-pointed")
                assert pointed == benchmark(regina[n], "pointed_cyclic"), n
                pointed_reverse = from_executable(executable, n, "--reflections", "--vertex-pointed")
                assert pointed_reverse == benchmark(regina[n], "pointed_reversing"), n
                suffix = f", {sum(pointed.values())//(12*n)} vertex-pointed classes"
        print(f"N={n}: {sum(actual.values())//(12*n)} oriented classes, "
              f"{sum(reversing.values())//(12*n)} self-mirror{suffix}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("sizes", type=int, nargs="*", default=range(1, 9))
    args = parser.parse_args()
    verify(str(args.executable.resolve()), args.sizes)
