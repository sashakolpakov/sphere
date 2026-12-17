"""Compare full completions against independently selected noncrossing face parts."""

from itertools import permutations, product

from verify_regular_dihedral_triangle_transfer import compatible, connected, cycles, inv, then


def face_choices(face):
    size = len(face)
    following = [(j + 1) % size for j in range(size)]
    for order in permutations(range(size)):
        components, _ = cycles(order)
        rest, _ = cycles(then(inv(order), following))
        if len(components) + len(rest) == size + 1:
            yield size - len(components), [[face[j] for j in block] for block in components]


def number_from_faces(u, v):
    t = then(v, inv(u))
    faces = cycles(t)[0]
    budget = len(cycles(u)[0]) - 1
    count = 0
    for pieces in product(*(face_choices(f) for f in faces)):
        if sum(rank for rank, _ in pieces) != budget:
            continue
        kappa = list(range(len(u)))
        for _, blocks in pieces:
            for block in blocks:
                for i, j in zip(block, block[1:] + block[:1]):
                    kappa[i] = j
        count += connected(u, kappa)
    return count


if __name__ == "__main__":
    checked = 0
    for n in range(1, 5):
        pool = list(permutations(range(n)))
        full = [h for h in pool if len(cycles(h)[0]) == 1]
        for u in pool:
            for v in pool:
                if compatible(u, v):
                    direct = sum(compatible(u, h) and compatible(v, h) for h in full)
                    assert direct == number_from_faces(u, v)
                    checked += 1
    bank_counts = []
    for m in range(1, 6):
        u = [i ^ 1 for i in range(2 * m)]
        v = [(i - 1 if i % 2 == 0 else i + 1) % (2 * m) for i in range(2 * m)]
        count = number_from_faces(u, v)
        assert count >= 2 ** (m - 1)
        bank_counts.append(count)
    print(f"Checked {checked} connected plane pairs; alternating banks give {bank_counts}.")
