"""Check every inherited rail sector at the two private joins and binding arch."""

from pathlib import Path
from runpy import run_path


source = run_path(str(Path(__file__).with_name("verify_reordered_private_rail_joins.py")))
rows = source["rs"]
edge_at = source["physical_edge"]
switch = source["switch"]
regina = source["R"]


def edge(tri, cell, left, right):
    return edge_at(tri, rows, cell, left, right)


def sectors(rail):
    return [(em.simplex().index(), tuple(sorted((em.vertices()[0], em.vertices()[1]))))
            for em in rail.embeddings()]


def cyclically_equal(first, second):
    return len(first) == len(second) and any(
        first == orientation[i:] + orientation[:i]
        for orientation in (second, second[::-1]) for i in range(len(second)))


def joined_at(tri, first, second, left_out, right_out, tip):
    old_words = [sectors(edge(tri, cell, "A", "C")) for cell in (first, second)]
    assert set(old_words[0]).isdisjoint(old_words[1])
    switch(tri, rows, (first, rows[first].index(left_out)),
           (second, rows[second].index(right_out)), "A", tip)
    rail = edge(tri, first, "A", "C")
    assert edge(tri, second, "A", "C") == rail
    merged = sectors(rail)
    assert len(set(merged)) == len(merged)
    assert set(merged) == set(old_words[0]) | set(old_words[1])
    for word in old_words:
        assert cyclically_equal(word, [item for item in merged if item in set(word)])
    return list(map(len, old_words))


tri = regina.Triangulation3(source["base"])
h0, h1, t0, t1 = (source[z] for z in ("h0", "h1", "t0", "t1"))
w, r, q = (source[z] for z in ("w", "r", "qn"))
assert len({edge(tri, i, "A", "C").index() for i in (h0, h1, source["native"])}) == 3
d_lengths = joined_at(tri, h0, h1, "H" + w, w, "D14")
q_lengths = joined_at(tri, t0, t1, r, r, q)
global_word = sectors(edge(tri, source["native"], "A", "C"))
data_cell = source["site"]
private_word = sectors(edge(tri, data_cell, "C", q))
assert len(private_word) == 2 and set(global_word).isdisjoint(private_word)

def join_mark(tri, flank):
    ends = [i for i, row in enumerate(rows) if set(row) == {"A", "C", q, flank}]
    assert len(ends) == 2
    slots = [(i, rows[i].index(flank)) for i in ends]
    assert len({tri.tetrahedron(i).triangle(f).index() for i, f in slots}) == 1
    return slots

before_marks = [join_mark(tri, flank) for flank in (r, w)]
for result in source["valid"]:
    word = sectors(edge(result, source["native"], "A", "C"))
    assert set(word) == set(global_word) | set(private_word)
    assert cyclically_equal(global_word, [item for item in word if item in set(global_word)])
    assert [join_mark(result, flank) for flank in (r, w)] == before_marks
    print(dict(D_join_lengths=d_lengths, Q_join_lengths=q_lengths, before=len(global_word),
               private=len(private_word), after=len(word), marked_facets=before_marks))
