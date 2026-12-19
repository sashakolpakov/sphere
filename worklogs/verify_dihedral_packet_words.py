"""Test simultaneous normal form witnesses and packet label assignments."""

from random import Random


def rep(d, i):
    return min(i % d, (-i) % d)


def packet_actions(d, packets):
    assert sorted(x for p in packets for x in p) == list(range(2, (d + 1) // 2))
    u = list(range(d))
    for p in packets:
        assert len(p) == 5 and sorted(p) == list(p)
        for x, y in zip(p, p[1:] + p[:1]):
            u[x] = y
            u[-y] = d - x
    h = u.copy()
    h[-1], h[0], h[1] = 0, 1, d - 1
    for i in range(d):
        assert h[-h[i]] == (-i) % d
        j = i
        for _ in range(5):
            j = h[j]
        assert j == {0: d - 1, 1: 0, d - 1: 1}.get(i, i)
    return u, h


def prescribe(d, turns, forbidden):
    # Each turn is a nonzero power of u followed by a translation.
    s = (d - 3) // 2
    length = sum(min(k, 5 - k) for k, _ in turns)
    assert d % 20 == 3 and d >= 203 and s >= 80 * length * length
    available = set(range(2, s + 2))
    packets = []
    starts = []
    for iteration in range(3 * length + 1):
        x = min(available)
        if iteration % 2:
            x = d - x
        starts.append(x)
        for step, (k, a) in enumerate(turns):
            at = rep(d, x)
            assert at in available
            pool = sorted(available)
            pivot = pool.index(at)
            order = pool[pivot + 1 :] + pool[:pivot]
            last = step == len(turns) - 1
            for j in range(4, len(order) - 4):
                out = order[j]
                y = out if x <= d // 2 else d - out
                nxt = (y + a) % d
                key = rep(d, nxt)
                if last:
                    if nxt == forbidden(starts[-1]):
                        continue
                elif key not in available or key in (at, out):
                    continue
                break
            else:
                raise AssertionError("No fresh output")
            before = [v for v in order[:j] if v != key]
            after = [v for v in order[j + 1 :] if v != key]
            distance = k if x <= d // 2 else 5 - k
            packet = sorted([at, out] + before[: distance - 1] + after[: 4 - distance])
            assert len(packet) == 5
            packets.append(packet)
            available.difference_update(packet)
            x = nxt
    assert len(set(starts)) == 3 * length + 1
    rest = sorted(available)
    packets.extend(rest[j : j + 5] for j in range(0, len(rest), 5))
    u, h = packet_actions(d, packets)
    for start in starts:
        x = start
        for k, a in turns:
            for _ in range(k):
                x = u[x]
            x = (x + a) % d
        assert x != forbidden(start)
    return packets, u, h


def check_labels(d, packets, u, h):
    # Superimpose the four free integer labels using powers of 10.
    labels = [0] * d
    for p in packets:
        for i, x in enumerate(p[:-1]):
            labels[x] = 10**i
        labels[p[-1]] = -1111
        for x in p:
            labels[-u[x]] = -labels[x]
    assert 4 * len(packets) == 2 * (d - 3) // 5
    for x in range(d):
        assert labels[x] == -labels[-u[x]]
        val = 0
        y = x
        for _ in range(5):
            val += labels[y]
            y = u[y]
        assert val == 0 and y == x

    # The distinguished commutator isolates this degree from all later ones.
    def shifted_power(i, k):
        v = (i - k) % d
        for _ in range(5):
            v = h[v]
        return (v + k) % d

    def noncommuting(k):
        return any(
            shifted_power(shifted_power(i, k), 0)
            != shifted_power(shifted_power(i, 0), k)
            for i in [0, 1, d - 1]
        )

    assert noncommuting(d + 1)
    assert not noncommuting(d - 19)


def main():
    rng = Random(31)
    for length in range(1, 7):
        d = 20 * max(10, 8 * length * length) + 3
        for _ in range(3):
            turns = [(rng.choice([1, 4]), rng.randrange(1, d)) for _ in range(length)]
            packets, u, h = prescribe(d, turns, lambda x, d=d: (x + 2) % d)
            check_labels(d, packets, u, h)
    check_labels(2563, *prescribe(2563, [(2, 7), (3, 0)], lambda x: x))
    print(
        "Verified fresh-packet trajectories, reflection identities, isolating commutators and labels."
    )


if __name__ == "__main__":
    main()
