"""Check the invariant sphere-atom identity, quotient cut path, and relay inverse."""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod

from verify_all_colour_sphere_atom_series import atom, canonical, power_coefficient
from verify_edge_orbit_sphere_registration import inverse, triangulation
from verify_odd_return_sphere_doubles import mixed_labels, rooted_pair
from verify_zero_cost_odd_return_welds import cuts, cycles, join, near_shore, sphere


def odd_cycles(pair):
    return [(i, c) for i, row in enumerate(pair) for c in cycles(row) if len(c) % 2]


def native_atom(pair):
    r, g = pair
    return atom((r, inverse(r), g, inverse(g)))


def pair_census():
    all_masses = [0]
    atom_masses = [0]
    full_inaccessible = [0]
    atom_inaccessible = [0]
    bonds = 0
    primitive, terminal, turns = ([0], [0], [0])
    for degree in range(1, 6):
        perms = list(permutations(range(degree)))
        representatives = {}
        for p in perms:
            representatives.setdefault(tuple(sorted(map(len, cycles(p)))), p)
        total = core = inaccess_total = inaccess_core = Fraction(0)
        base = selected = turning = Fraction(0)
        for lengths, r in representatives.items():
            aut_r = prod(k**m * factorial(m) for k, m in Counter(lengths).items())
            for g in perms:
                pair = r, g
                odds = odd_cycles(pair)
                if len(odds) != 2 or not sphere(pair):
                    continue
                weight = Fraction(1, aut_r)
                total += weight
                labels = mixed_labels(*pair)
                accessible = odds[0][0] != odds[1][0] and bool(
                    {labels[i] for i in odds[0][1]}
                    & {labels[i + degree] for i in odds[1][1]}
                )
                if not accessible:
                    inaccess_total += weight
                if not native_atom(pair):
                    continue
                core += weight
                if not accessible:
                    inaccess_core += weight
                used = set()
                station_cuts = cuts(pair)
                if not station_cuts:
                    base += weight
                    for side, (colour, circuit) in enumerate(odds):
                        if colour == 0:
                            selected += weight * len(circuit)
                            turning += weight * len(circuit) * len(odds[1 - side][1])
                for bond, shore in station_cuts.items():
                    (colour, a), (_, b) = sorted(bond)
                    assert not used.intersection(bond)
                    used.update(bond)
                    circuit = next(c for c in cycles(pair[colour]) if a in c)
                    assert len(circuit) % 2 == 0
                    assert (circuit.index(a) - circuit.index(b)) % 2 == 1
                    assert all(not (set(c) & shore) or set(c) <= shore for _, c in odds)
                    assert sum(set(c) <= shore for _, c in odds) == 1
                    bonds += 1
        primitive.append(base)
        terminal.append(selected)
        turns.append(turning)
        all_masses.append(total)
        atom_masses.append(core)
        full_inaccessible.append(inaccess_total)
        atom_inaccessible.append(inaccess_core)
        for full, atomic in (
            (all_masses, atom_masses),
            (full_inaccessible, atom_inaccessible),
        ):
            predicted = sum(
                atomic[k] * power_coefficient([1, 1, 7], 2 * k, (degree - k) // 2)
                for k in range(1, degree + 1)
                if (degree - k) % 2 == 0
            )
            assert predicted == full[degree]
        print("stations", degree, "all mass", total, "native atom mass", core)
    print("quotient bonds checked", bonds)
    ordinary = [0, 0, 1, 0, 7, 0]
    words = [1]
    for d in range(1, 6):
        words.append(
            sum(words[d - i] * (ordinary[i] + turns[i]) for i in range(1, d + 1))
        )
        predicted = primitive[d] + sum(
            terminal[i] * words[d - i - j] * terminal[j]
            for i in range(1, d)
            for j in range(1, d - i + 1)
        )
        assert atom_masses[d] == predicted, (d, predicted, atom_masses[d])
        print(
            "stations",
            d,
            "both graphs atomic",
            primitive[d],
            "red terminals",
            terminal[d],
            "red-in turning blocks",
            turns[d],
        )


def station_form(rows):
    n = len(rows[0])
    result = []
    for c in (0, 2):
        back = inverse(rows[c + 1])
        result.append(
            tuple(
                2 * back[i // 2] if i % 2 else 2 * rows[c][i // 2] + 1
                for i in range(2 * n)
            )
        )
    return tuple(result)


def ordinary_inventory():
    inventory = []
    for n in range(1, 5):
        perms = list(permutations(range(n)))
        seen = set()
        tally = Counter()
        for triple in product(perms, repeat=3):
            rows = (tuple(range(n)), *triple)
            key = canonical(rows)
            if key is None or key in seen:
                continue
            seen.add(key)
            if not atom(rows) or not triangulation(rows).isSphere():
                continue
            pair = station_form(rows)
            circuit = next(c for c in cycles(pair[0]) if 0 in c)
            tally[len(circuit)] += 1
            if n <= 3:
                inventory.extend((pair, tail) for tail in circuit if tail != 0)
        print(
            "relay chambers",
            2 * n,
            "length:frequency",
            sorted(tally.items()),
            "total exits",
            sum((k - 1) * v for k, v in tally.items()),
        )
    return inventory


def check_word(letters):
    left = ((0,), (0,))
    right = ((1, 2, 0), (1, 2, 0))
    chain, tail = left, 0
    input_blocks = []
    for pair, exit_tail in letters:
        offset = len(chain[0])
        chain = join(chain, pair, 0, tail, 0)
        tail = offset + exit_tail
        input_blocks.append(set(range(offset, len(chain[0]))))
    chain = join(chain, right, 0, tail, 0)
    assert sphere(chain)
    # The direct cut finder does not enumerate subsets of an exponential-size
    # vertex set as the small-census matching test does.
    native = tuple(
        tuple(2 * row[i // 2] + 1 - i % 2 for i in range(2 * len(row))) for row in chain
    )
    assert not cuts(native)
    terminal = next(i for i, j in enumerate(chain[1]) if i == j)
    near = []
    for bond in cuts(chain):
        near.append((near_shore(chain, bond, terminal), bond))
    near.sort(key=lambda item: len(item[0]))
    assert len(near) == len(letters) + 1
    recovered = list(chain[0])
    for _, bond in near:
        (_, a), (_, b) = sorted(bond)
        recovered[a], recovered[b] = recovered[b], recovered[a]
    for k, (pair, exit_tail) in enumerate(letters):
        sites = near[k + 1][0] - near[k][0]
        entrance = next(i for _, i in near[k][1] if i in sites)
        exit_site = next(i for _, i in near[k + 1][1] if i in sites)
        assert sites == input_blocks[k]
        assert exit_site - entrance == exit_tail
        assert all(
            recovered[entrance + i] == entrance + j for i, j in enumerate(pair[0])
        )
    return rooted_pair(*chain, terminal)


def main():
    pair_census()
    stock = ordinary_inventory()
    words = [()]
    words += [(letter,) for letter in stock]
    words += [(a, stock[(7 + 31 * i) % len(stock)]) for i, a in enumerate(stock)]
    outputs = {check_word(word) for word in words}
    assert len(outputs) == len(words)
    print("recovered nonisomorphic native sphere-atom words", len(words))


if __name__ == "__main__":
    main()
