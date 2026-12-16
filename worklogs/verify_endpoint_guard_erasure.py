"""Check removal of a null segment whose two ends alone are rotation-adjacent."""

from itertools import permutations, product

from verify_aligned_word_macro import is_planar, numbered


def cases(length):
    witness = list(range(length))
    copy = list(range(length, 2*length))
    head, tail = 2*length, 2*length+1
    count = interrupted = 0
    for mask in range(1, 1 << length):
        extras = {i: 2*length+2+i for i in witness if mask & (1 << i)}
        options = []
        for i in witness:
            pair = [witness[i], copy[i]]
            if i not in extras:
                options.append([pair])
            elif i in (0, length-1):
                options.append([pair + [extras[i]]])
            else:
                options.append([[witness[i], *v] for v in permutations([copy[i], extras[i]])])
        for group in product(*options):
            rotations = [*group, [head], [tail]]
            extra_options = [[list(perm)] for perm in permutations(extras.values())]
            extra_options.append([[site] for site in extras.values()])
            for extra_rows in extra_options:
                for order in ([head, *copy, tail], [*copy, head], copy):
                    rows = [witness, order, *extra_rows] + [[i] for i in [head, tail] if i not in order]
                    old_rows, old_rot = numbered(rows, rotations)
                    if not is_planar(old_rows, old_rot):
                        continue
                    shortened = [[s for s in row if s not in copy] for row in rows]
                    shortened = [row for row in shortened if row]
                    kept_orders = [[s for s in ring if s not in copy] for ring in rotations]
                    new_rows, new_rot = numbered(shortened, kept_orders)
                    assert is_planar(new_rows, new_rot)
                    count += 1
                    interrupted += any(group[i][1] == e for i,e in extras.items())
    return count, interrupted


if __name__ == '__main__':
    for length in (3,4,5):
        tested, interrupted = cases(length)
        assert interrupted > 0
        print(length, 'planar raw / internally interrupted', (tested, interrupted))
