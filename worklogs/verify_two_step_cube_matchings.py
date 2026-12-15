"""Check the two possible providers and the exact recovery of every local matching."""

from collections import defaultdict
from random import Random


def verify(d, rng):
    fields = {}
    providers = defaultdict(set)
    used = set()
    for v in range(1 << d):
        if v.bit_count() % 2:
            continue
        ports = rng.sample(range(d), d)
        fields[v] = set()
        for i, j in zip(ports[::2], ports[1::2], strict=True):
            pair = tuple(sorted((i, j)))
            endpoints = tuple(sorted((v ^ (1 << i), v ^ (1 << j))))
            fields[v].add(pair)
            providers[endpoints].add(v)
            for k in pair:
                assert (v, k) not in used
                used.add((v, k))
    assert len(used) == (1 << (d - 1)) * d

    recovered = defaultdict(set)
    duplicates = 0
    for (a, b), supplied in providers.items():
        change = a ^ b
        positions = tuple(i for i in range(d) if change >> i & 1)
        assert len(positions) == 2
        common = [a ^ (1 << i) for i in positions]
        assert supplied.issubset(common)
        bits = [v in supplied for v in common]
        assert any(bits)
        duplicates += all(bits)
        for v, present in zip(common, bits, strict=True):
            if present:
                recovered[v].add(positions)
    assert fields == recovered
    print(f"D={d}: {len(fields)} writers, {len(used)} native edges, "
          f"{len(providers)} simple output edges, {duplicates} duplicate pairs")


if __name__ == "__main__":
    rng = Random(271828)
    for dimension in range(4, 16, 2):
        verify(dimension, rng)
