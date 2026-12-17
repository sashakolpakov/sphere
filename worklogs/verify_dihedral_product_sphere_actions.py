"""Enumerate subgroups in GAP and recognize the native spaces with Regina."""

import ast
import subprocess
from collections import Counter
from itertools import combinations
from math import gcd, lcm

from verify_full_wreath_native_doubling import compose, cycles, inverse, triangulation


def subgroup_actions(m, l):
    def permutation(move):
        result = []
        for i in range(m):
            for j in range(l):
                a, b = move(i, j)
                result.append(1 + l * (a % m) + b % l)
        return result

    x = permutation(lambda i, j: (i + 1, j))
    y = permutation(lambda i, j: (i, j + 1))
    t = permutation(lambda i, j: (-i, -j))
    program = f"""
SizeScreen([100000,100]);;
x:=PermList({x});; y:=PermList({y});; t:=PermList({t});;
g:=Group(x,y,t);;
for cc in ConjugacyClassesSubgroups(g) do
  h:=Representative(cc);;
  cs:=RightCosets(g,h);; n:=Length(cs);;
  act:=ActionHomomorphism(g,cs,OnRight);;
  forms:=List([x*t,t,y], z->List([1..n], i->i^Image(act,z)-1));;
  Print(forms,"\\n");
od;
QUIT;
"""
    proc = subprocess.run(["gap", "-q", "-b"], input=program, text=True,
                          capture_output=True, check=True)
    return [ast.literal_eval(line) for line in proc.stdout.splitlines() if line.strip()]


def expected(m, l):
    inventory = Counter()
    for d in range(1, gcd(m, l) + 1):
        if m % d or l % d:
            continue
        for u in range(d):
            if gcd(u, d) != 1:
                continue
            # Reduce the diagonal generator in the two cyclic factors modulo two.
            dimension = int(m % 2 == 0) + int(l % 2 == 0)
            nonzero = (m % 2 == 0 and m // d % 2) or (l % 2 == 0 and l // d * u % 2)
            number = 2 ** (dimension - int(bool(nonzero)))
            inventory[m * l // d, True] += number
            inventory[2 * m * l // d, d == 1] += 1
    return inventory


def check(m, l):
    counted = Counter()
    for action in subgroup_actions(m, l):
        n = len(action[0])
        slots = (*action, list(range(n)))
        passport = [
            lcm(*(len(c) for c in cycles(compose(p, inverse(q)))))
            for p, q in combinations(slots, 2)
        ]
        if passport == [m, 2, 2, 2, 2, l]:
            counted[n, triangulation(slots).isSphere()] += 1
    assert counted == expected(m, l), (m, l, counted, expected(m, l))
    return sum(counted.values())


if __name__ == "__main__":
    total = 0
    for pair in [(3, 3), (3, 4), (4, 4), (3, 6), (4, 6), (5, 5), (6, 6)]:
        total += check(*pair)
    print(f"Subgroup counts and Regina recognition agree on all {total} retained actions.")
