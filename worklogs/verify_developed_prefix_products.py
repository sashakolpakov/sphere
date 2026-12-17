"""Check the nonabelian state-cycle formula on finite permutations and free words."""

from random import Random
from verify_growing_common_power_roots import compose, inverse
from verify_primitive_fills_of_the_full_height_root import reduce_word, inverse_word


def check_formula(n, root, heights, one, multiply, invert):
    half = n//2
    prefix = [one]
    for height in heights:
        prefix.append(multiply(prefix[-1], height))
    first = prefix[half]
    second = multiply(invert(first), prefix[-1])
    transport = multiply(root, invert(first))
    ref = multiply(invert(second), multiply(invert(root), multiply(first, invert(root))))
    period = list(heights) + [ref]
    for height in [ref] + list(heights):
        prefix.append(multiply(prefix[-1], height))
    assert prefix[n] == invert(multiply(transport, transport))
    states = [multiply(invert(prefix[s]), multiply(transport, prefix[s+half]))
              for s in range(n)]
    assert states[0] == root
    for s in range(n):
        step = (s+half+1) % n
        assert states[step] == multiply(invert(period[(step-1) % n]), invert(states[s]))
    return states, prefix


if __name__ == "__main__":
    rng = Random(312)
    ident = tuple(range(11))
    for n in range(3, 64, 2):
        words = [tuple(rng.sample(ident, len(ident))) for _ in range(n)]
        check_formula(n, words[0], words[1:], ident, compose, inverse)
    for b in (6, 12, 30, 60):
        order = rng.sample(range(b), b)
        word = {}
        pi = {}
        for i, j, k in zip(order[::3], order[1::3], order[2::3]):
            pi.update({i: j, j: k, k: i})
            word.update({i: (i+1,), j: (j+1,), k: (-j-1, -i-1)})
        heights = [word[t] for j in range(b) for t in (j, pi[j], pi[pi[j]])]
        states, prefix = check_formula(3*b+1, (), heights, (), reduce_word, inverse_word)
        assert all(prefix[3*j] == () for j in range(b+1))
        assert len({v for w in word.values() for v in (w, inverse_word(w))}) == 2*b
        print(f"{b} addresses, {len(states)} state triangles, {2*b+1} prefix poles available")
