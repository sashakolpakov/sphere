"""Unlabelled fixed-square census. Pass the compiled passport enumerator for q=3."""

import argparse
import subprocess

from collections import Counter
from functools import cache
from itertools import permutations, product

from regina import engine as regina
from verify_square_component_registrations import seed_certificate, template, types
from verify_triangular_partition_sphere_transfer import partition, planar_connected, sphere_table


@cache
def trivial_square_group(parts):
    names = {name: i for i, name in enumerate(sorted(set(parts)))}
    group = regina.GroupPresentation(len(names)-1)
    for i in range(0, len(parts), 4):
        relation = regina.GroupExpression()
        for j in range(4):
            letter = names[parts[i+j]]
            if letter:
                relation.addTermLast(letter-1, (-1)**j)
        group.addRelation(relation)
    group.simplify()
    if group.countGenerators() == 0:
        return True
    if not group.abelianisation().isTrivial():
        return False
    return None


def square_relabellings(q):
    for blocks in permutations(range(q)):
        for offsets in product(range(4), repeat=q):
            yield tuple(4*blocks[i//4] + ((i % 4) ^ offsets[i//4]) for i in range(4*q))


def renamed(c, f):
    result = [None]*len(c)
    for x, y in enumerate(c):
        result[f[x]] = f[y]
    return tuple(result)


def brute_representatives(q, actions):
    seen = set()
    for c in permutations(range(4*q)):
        if c in seen:
            continue
        sizes = Counter(partition(c)).values()
        if len(sizes) > q+1 or sum(length not in (2, 3) for length in sizes) > 1:
            continue
        seen.update(renamed(c, g) for g in actions)
        yield c


def census(q, generator=None):
    n = 4*q
    a, b = tuple(i^1 for i in range(n)), tuple(i^3 for i in range(n))
    counts, signatures = Counter(), set()
    actions = list(square_relabellings(q))
    if generator:
        output = subprocess.check_output([generator, str(q)], text=True)
        codes = output.splitlines()
        assert len(codes) == len(set(codes))
        reps = (tuple(ord(v)-ord('A') for v in code) for code in codes)
    else:
        reps = brute_representatives(q, actions)
    for c in reps:
        if not planar_connected(a, c) or not planar_connected(b, c):
            assert not generator
            continue
        counts['planar classes after rank budget'] += 1
        group_trivial = trivial_square_group(partition(c))
        tri = sphere_table((a, b, c))
        signature = tri.isoSig()
        tri.simplify()
        actual = tri.isSphere()
        if group_trivial is not None:
            assert actual == group_trivial
        else:
            counts['needed recognition'] += 1
        if actual:
            counts['D_q'] += 1
            signatures.add(signature)
            if generator:
                d, roles, exceptional = template(a, b, c)
                seed_size = len(seed_certificate(types(c, d, roles), exceptional))
                counts[f'seeds {seed_size}'] += 1
            stabilizer = sum(all(g[c[i]] == c[g[i]] for i in range(n)) for g in actions)
            counts['labelled sphere tables'] += len(actions)//stabilizer
    counts['unmarked sphere signatures'] = len(signatures)
    return counts


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generator', help='compiled enumerate_fixed_square_passports.cpp')
    generator = parser.parse_args().generator
    for q in range(1, 4 if generator else 3):
        counts = census(q, generator)
        if generator and q <= 2:
            brute = census(q)
            assert brute == Counter({k: v for k, v in counts.items() if not k.startswith('seeds ')})
        print(q, dict(counts), flush=True)
