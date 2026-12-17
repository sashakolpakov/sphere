"""Check the binary filter and sphere multiplicities against independent native routines."""
import argparse
import json
import subprocess
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory

from regina import engine as regina

from verify_clock_cycle_substitution import cycles, six_word_nullity, transitive
from verify_flag_origami_realization import flag_matchings
from verify_matching_conjugates_on_six_site_faces import graph_group, matchings
from verify_simultaneous_cube_insertions import material


def match_rows(u):
    faces = list(cycles(u))
    for pairs in matchings(list(range(len(faces)))):
        for phases in product(range(3), repeat=len(pairs)):
            v = list(range(len(u)))
            for (left, right), phase in zip(pairs, phases):
                first, second = faces[left], faces[right]
                for j, i in enumerate(first):
                    k = second[(phase-j) % 3]
                    v[i], v[k] = k, i
            yield tuple(v)


def presentation_key(u, s, v):
    faces = sorted((min(face), set(face)) for face in cycles(u))
    owner = {i: start for start, face in faces for i in face}
    labels = [0] * len(u)
    components = []
    for start, face in faces:
        pool = set(face)
        for x in (u, s):
            pool.update(x[i] for i in face)
        merged = [c for c in components if c & pool]
        components = [c for c in components if not c & pool] + [pool.union(*merged)]
    rank = 0
    for start, face in faces:
        target = owner[v[start]]
        if target < start:
            continue
        here = next(c for c in components if start in c)
        there = next(c for c in components if target in c)
        if here is not there:
            here.update(there)
            components.remove(there)
        else:
            rank += 1
            for i in face:
                labels[i], labels[v[i]] = rank, -rank
    assert len(components) == 1
    used = set()
    words = set()
    for circuit in cycles(tuple(s[v[i]] for i in range(len(v)))):
        if circuit[0] in used:
            continue
        used.update(v[i] for i in circuit)
        word = []
        for i in circuit:
            a = labels[i]
            if a and word and a == -word[-1]:
                word.pop()
            elif a:
                word.append(a)
        while word and word[0] == -word[-1]:
            word = word[1:-1]
        if word:
            inverse = [-a for a in reversed(word)]
            words.add(min(tuple(w[j:]+w[:j]) for w in (word, inverse) for j in range(len(w))))
    return rank, tuple(sorted(words))


def group_from_record(record):
    group = regina.GroupPresentation(record["rank"])
    for row in record["relators"]:
        word = regina.GroupExpression()
        for letter in row:
            word.addTermLast(abs(letter)-1, 1 if letter > 0 else -1)
        group.addRelation(word)
    return group


def cube():
    """Eight vertices, three coordinate flips, opposite rotations at opposite parities."""
    u, s = [], []
    for v in range(8):
        direction = -1 if v.bit_count() % 2 else 1
        u.extend(3*v+(j+direction) % 3 for j in range(3))
        s.extend(3*(v ^ (1 << j))+j for j in range(3))
    return tuple(u), tuple(s)


def audit(executable, inputs):
    cases = [' '.join(map(str, (len(u), *u, *s))) for u, s in inputs]
    output = subprocess.run([executable], input='\n'.join(cases)+'\n', text=True,
                            check=True, capture_output=True).stdout
    records = [json.loads(line) for line in output.splitlines()]
    for idx, (u, s) in enumerate(inputs):
        grouped = [rec for rec in records if rec['map'] == idx]
        summaries = [rec for rec in grouped if rec.get('done')]
        summary, = summaries
        passing = [rec for rec in grouped if not rec.get('done')]
        assert len(passing) == summary['presentations']
        totals = Counter(enumerated=0, connected=0, positive_binary_rank=0, sphere=0)
        classes = Counter()
        sphere_by_class = {}
        for v in match_rows(u):
            totals['enumerated'] += 1
            if not transitive((s, u, v)):
                continue
            totals['connected'] += 1
            if six_word_nullity((s, u, v)):
                totals['positive_binary_rank'] += 1
                continue
            key = presentation_key(u, s, v)
            classes[key] += 1
            answer = material((s, u, v)).isSphere()
            assert sphere_by_class.setdefault(key, answer) == answer
            totals['sphere'] += answer
        for key in ('enumerated', 'connected', 'positive_binary_rank'):
            assert totals[key] == summary[key]
        assert sum(rec['multiplicity'] for rec in passing) == (
            totals['connected'] - totals['positive_binary_rank'])
        assert len(classes) == len(passing)
        grouped_spheres = 0
        for rec in passing:
            v = tuple(rec['v'])
            key = rec['rank'], tuple(map(tuple, rec['relators']))
            assert key == presentation_key(u, s, v)
            assert classes.pop(key) == rec['multiplicity']
            assert all(v[v[i]] == i and v[i] != i and v[u[i]] == u[u[v[i]]]
                       for i in range(len(v)))
            assert six_word_nullity((s, u, v)) == 0
            signed = group_from_record(rec)
            independent = graph_group(s, u, v)
            assert signed.abelianisation() == independent.abelianisation()
            signed.simplify()
            answer = material((s, u, v)).isSphere()
            if signed.countGenerators() == 0:
                assert answer
            grouped_spheres += rec['multiplicity'] * int(answer)
        assert grouped_spheres == totals['sphere']
        print(idx, dict(totals), "grouped presentations", len(passing), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--binary', type=Path)
    args = parser.parse_args()
    inputs = [flag_matchings(tri)[:2] for tri in (
        regina.Example3.threeSphere(), regina.Example3.sphereBundle())]
    u, s = cube()
    relabelling = list(range(len(u)))
    Random(173).shuffle(relabelling)

    def rename(row):
        result = list(range(len(row)))
        for i, target in enumerate(row):
            result[relabelling[i]] = relabelling[target]
        return tuple(result)

    inputs.append((rename(u), rename(s)))
    if args.binary:
        audit(args.binary.resolve(), inputs)
        return
    with TemporaryDirectory() as temp:
        exe = Path(temp)/'counter'
        src = Path(__file__).with_name('count_face_chart_matchings.cpp')
        subprocess.run(['c++', '-std=c++17', '-O3', str(src), '-o', str(exe)], check=True)
        audit(exe, inputs)


if __name__ == '__main__':
    main()
