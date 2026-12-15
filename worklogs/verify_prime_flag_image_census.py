"""Classify induced flag images and sphere endpoints on two small prime trees."""

from collections import Counter
from itertools import combinations, permutations
from math import factorial
from shutil import which
from subprocess import run

from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


COLOURS = tuple(range(4))
PAIRS = tuple(combinations(COLOURS, 2))
FLAGS = tuple(permutations(COLOURS))


def odd(word):
    return sum(a > b for i, a in enumerate(word) for b in word[i + 1:]) % 2


def deck_stabilizer(rows):
    n = len(rows[0])
    backwards = tuple(map(inverse, rows))
    adj = [tuple(n + row[v] for row in rows) for v in range(n)]
    adj += [tuple(row[v] for row in backwards) for v in range(n)]
    pair_types = {}
    for i, j in PAIRS:
        profile = sorted(map(len, cycles(compose(backwards[j], rows[i]))))
        pair_types[i, j] = pair_types[j, i] = profile

    def compatible(q, base):
        image = {0: base}
        queue = [0]
        for x in queue:
            for i, y in enumerate(adj[x]):
                z = adj[image[x]][q[i]]
                if y not in image:
                    image[y] = z
                    queue.append(y)
                elif image[y] != z:
                    return False
        return len(set(image.values())) == 2 * n

    stabilizer = []
    for q in FLAGS:
        if all(pair_types[i, j] == pair_types[q[i], q[j]] for i, j in PAIRS):
            start = n * odd(q)
            if any(compatible(q, base) for base in range(start, start + n)):
                stabilizer.append(q)
    return stabilizer


def flag_generators(rows):
    """The native a=s0s1, b=s1s2, t=s1s3 acting on the oriented flags."""
    n = len(rows[0])
    back = tuple(map(inverse, rows))
    result = []
    for i, j in ((0, 1), (1, 2), (1, 3)):
        images = []
        for ordering in FLAGS:
            for point in range(n):
                colours = list(ordering)
                other = point
                for move in (i, j):
                    if move == 3:
                        row = (back if odd(ordering) else rows)[colours[3]]
                        other = row[other]
                    else:
                        colours[move], colours[move + 1] = colours[move + 1], colours[move]
                images.append(n * FLAGS.index(tuple(colours)) + other + 1)
        result.append(images)
    return result


def gap_check(examples, n):
    program = []
    for (stabilizer_order, sphere), rows in sorted(examples.items()):
        gens = ','.join('PermList(' + str(g) + ')' for g in flag_generators(rows))
        exponent = 24 // stabilizer_order
        program.append(f'G := Group({gens});;')
        program.append(f'if Size(G) <> 96 * {factorial(n)//2}^{exponent} then Error("order"); fi;')
        program.append(f'Print("ok {stabilizer_order} {int(sphere)}\\n");')
    program.append('QUIT;')
    result = run([which('gap') or 'gap', '-q', '-b', '-T'], input='\n'.join(program),
                 text=True, capture_output=True, check=True)
    answers = [line for line in result.stdout.splitlines() if line.startswith('ok ')]
    assert len(answers) == len(examples) and not result.stderr, (result.stdout, result.stderr)
    return len(answers)


def census(r, v):
    n = len(r)
    identity = tuple(range(n))
    stats = Counter()
    examples = {}
    maximal_even = Counter()
    genus = Counter()
    for t in permutations(identity):
        vwhite = compose(compose(t, v), inverse(t))
        if len(cycles(compose(r, inverse(vwhite)))) != 1:
            continue
        rows = (r, compose(t, v), identity, t)
        h = len(deck_stabilizer(rows))
        sphere = native_table(r, v, t).isSphere()
        stats[h, sphere] += 1
        if h == 1 and not odd(t):
            maximal_even[sphere] += 1
        examples.setdefault((h, sphere), rows)
        first = (n + 1 - len(cycles(t)) - len(cycles(compose(compose(t, v), inverse(r))))) // 2
        second = (n + 1 - len(cycles(rows[1])) - len(cycles(compose(t, inverse(r))))) // 2
        genus[h, sphere, bool(first and second)] += 1
    got = gap_check(examples, n)
    print(f'n={n}; two-tree registrations={sum(stats.values())}; native GAP representatives={got}', flush=True)
    print('deck size, nonspheres, spheres, both genera positive [nonspheres,spheres]', flush=True)
    for h in sorted({key[0] for key in stats}):
        print(h, stats[h, False], stats[h, True], genus[h, False, True], genus[h, True, True], flush=True)
    print('maximal image with T even [nonspheres,spheres]:', maximal_even[False], maximal_even[True], flush=True)
    print('first representatives (deck size, sphere, T, parity):', flush=True)
    for key, rows in sorted(examples.items()):
        print(key, rows[3], odd(rows[3]), flush=True)


if __name__ == '__main__':
    census((1, 0, 3, 4, 2), (0, 2, 1, 3, 4))
    census((1, 0, 3, 4, 2, 5, 6), (2, 1, 5, 3, 6, 0, 4))
