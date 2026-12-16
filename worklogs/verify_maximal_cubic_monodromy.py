"""Check the sign code and the finite return quotient for an explicit 168-point action."""
from itertools import combinations, product
from shutil import which
from subprocess import run

from verify_cubic_prism_sphere_actions import multiply, parent
from verify_full_wreath_native_doubling import compose, cycles, inverse, is_odd
from verify_prime_block_symmetric_monodromy import (
    insert_melon,
    simplex_chambers,
    two_colour_return,
)


def binary_rank(vectors):
    basis = {}
    for bits in vectors:
        while bits and bits.bit_length() in basis:
            bits ^= basis[bits.bit_length()]
        if bits:
            basis[bits.bit_length()] = bits
    return len(basis)


def sign_code(x, y):
    elements = [a for a in product(range(3), repeat=4) if (a[0]*a[3] - a[1]*a[2]) % 3 == 1]
    support = [i for i in range(24) if (x[i]+1, y[x[i]]+1, i+1).count(13) % 2]
    assert support == [6, 12, 16]
    left = {tuple(sorted(elements.index(multiply(g, elements[j])) for j in support)) for g in elements}
    assert len(left) == 24
    right = [sum(1 << elements.index(multiply(elements[j], g)) for j in support) for g in elements]
    assert binary_rank(right) == 17
    assert len({tuple(v >> j & 1 for v in right) for j in range(24)}) == 24
    print("24 distinguished sign coordinates, right-translation rank 17", flush=True)


def finite_group_check(x, y):
    degree = 7
    ident = list(range(degree))
    odd = [1, 0, 3, 4, 5, 6, 2]
    long_cycle = [1, 2, 3, 4, 5, 6, 0]
    transports = {1: long_cycle, 13: odd}
    xx = [degree*x[i] + j + 1 for i in range(24) for j in ident]
    yy = [degree*y[i] + transports.get(i+1, ident)[j] + 1 for i in range(24) for j in ident]
    # GAP multiplies permutations in path order.
    script = f"""
x:=PermList({xx});; y:=PermList({yy});; G:=Group(x,y);;
if Size(G) <> 24 * 2^17 * (Factorial(7)/2)^24 then Error("monodromy order"); fi;
H:=Stabilizer(G,1);; w:=x*y^2*x*y^-1;; rows:=[];;
for c in Cycles(w,[1..168]) do
    g:=RepresentativeAction(G,1,c[1]);; Add(rows,g*w^Length(c)*g^-1);;
od;
if Size(NormalClosure(H,Group(rows))) <> Size(H) then Error("return subgroup"); fi;
Print("verified full stabilizer from ",Length(rows)," literal returns\\n"); QUIT;
"""
    command = which("gap")
    if command is None:
        raise RuntimeError("This independent permutation-group check requires GAP")
    out = run([command, "-q", "-b"], input=script, text=True, capture_output=True, check=True)
    if "verified full stabilizer" not in out.stdout or "Error" in out.stderr:
        raise AssertionError((out.stdout, out.stderr))
    print(out.stdout.strip())


def bounded_periods(x, y):
    # The boundary of a 4-simplex has edge degree three, also dividing 180.
    # The largest admissible prime here exercises dense distributed padding.
    table = simplex_chambers()
    degree = 113
    old_size = len(table[0])
    assert old_size == 60
    insert_melon(table, 0, 0)
    for i in range(1, degree-old_size):
        insert_melon(table, 1, i)
    for c, d in combinations(range(4), 2):
        assert all(180 % len(word) == 0 for word in cycles(two_colour_return(table, c, d)))
    v = tuple(two_colour_return(table, 1, 3))
    r = tuple(two_colour_return(table, 0, 2))
    t = tuple(two_colour_return(table, 3, 2))
    pair = sorted((inverse(t), compose(inverse(t), r)), key=is_odd, reverse=True)
    assert not is_odd(v) and is_odd(pair[0]) and not is_odd(pair[1])
    ports = {1: v, 13: pair[0], 17: pair[1]}
    ident = tuple(range(degree))
    xx = tuple(degree*x[i]+j for i in range(24) for j in ident)
    yy = tuple(degree*y[i]+ports.get(i+1,ident)[j] for i in range(24) for j in ident)
    w = compose(inverse(yy), compose(xx, compose(yy, compose(yy, xx))))
    lengths = sorted({len(c) for c in cycles(w)})
    assert all(180 % length == 0 for length in lengths)
    print("Bounded order on", len(w), "sites with periods", lengths, flush=True)


if __name__ == "__main__":
    x, y = parent()
    sign_code(x, y)
    bounded_periods(x, y)
    finite_group_check(x, y)
