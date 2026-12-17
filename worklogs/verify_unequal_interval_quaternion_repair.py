"""Check the Schreier relators and their finite quotients with GAP."""
import shutil
import subprocess
from math import gcd

from verify_three_cycle_two_registers import compose, inverse


def orbits(permutation):
    unseen = set(range(len(permutation)))
    while unseen:
        orbit = []
        i = min(unseen)
        while i in unseen:
            unseen.remove(i)
            orbit.append(i)
            i = permutation[i]
        yield orbit


def return_words(a, word):
    """Read the physical F(a,b) word in the numerical b-tree at every cycle."""
    degree = len(a)
    ai = inverse(a)
    unseen = set(range(degree))
    relations = []
    while unseen:
        start = min(unseen)
        i = start
        path = []
        while i in unseen:
            unseen.remove(i)
            for letter in reversed(word):
                if letter == 1:
                    path.append(i + 1)
                    i = a[i]
                elif letter == -1:
                    i = ai[i]
                    path.append(-i - 1)
                elif letter == 2:
                    if i == degree - 1:
                        path.append(degree + 1)
                    i = (i + 1) % degree
                else:
                    assert letter == -2
                    if i == 0:
                        path.append(-degree - 1)
                    i = (i - 1) % degree
        assert i == start
        relations.append(list(reversed(path)))
    return relations


def comparison_word(u, v):
    return [1] + [2] * u + [-1] + ([-2] if v >= 0 else [2]) * abs(v)


def local_repairs(a, s, starts):
    donors = set()
    repairs = []
    station_at = {start: j for j, start in enumerate(starts)}
    for cycle in orbits(s):
        for j in cycle[:-1]:
            m, n = starts[j], a[starts[j]]
            first = j - j % 3
            f = station_at[m - 5]
            assert first - 6 <= f < first and s[f] == f and f not in donors
            donors.add(f)
            u, v = m - starts[f], n - starts[f]
            assert u == 5 and (u + v) % 4 == 0 and abs(v) < len(a)
            pair = [m + 1, -starts[f] - 1]
            assert pair in return_words(a, comparison_word(u, v))
            repairs.append(pair)
    assert len({abs(x) for pair in repairs for x in pair}) == 2 * len(repairs)
    return repairs


def check_shared_list(a):
    """Evaluate every physical return in Q8, in the normal form j^r i^s."""
    degree = len(a)
    lists = [[1, -2, -1, -2], [2, -1, -2, -1], [1] * 4]
    lists.extend(comparison_word(u, v) for u in range(1, 10)
                 for v in range(1 - degree, degree) if (u + v) % 4 == 0)
    for word in lists:
        for relation in return_words(a, word):
            r, s = 0, 0
            for letter in relation:
                i = abs(letter) - 1
                if i == degree:
                    t, l = degree if letter > 0 else -degree, 0
                else:
                    t, l = -a[i] - i + (2 if letter < 0 else 0), 1
                r, s = (r + (-1)**s * t + 2*s*l) % 4, s ^ l
            assert (r, s) == (0, 0)


def build(k, triples, local=False):
    pi = list(range(k))
    for i, j, l in triples:
        assert len({i, j, l}) == 3 and all(pi[v] == v for v in (i, j, l))
        pi[i], pi[j], pi[l] = j, l, i
    d = 3*k
    original = [3*(pi[j] if r < 2 else j) + r for j in range(k) for r in range(3)]
    # Local donors use the original numbering. Otherwise use the fixed bank.
    origin = 0 if local else 2
    if local:
        assert all(i > 0 and i % 4 == 0 for triple in triples for i in triple)
    s = [(original[(j + origin) % d] - origin) % d for j in range(d)]
    lengths = [1 if i == j else 3 for i, j in enumerate(s)]
    starts = []
    degree = 0
    for length in lengths:
        starts.append(degree)
        degree += length
    a = [starts[s[j]] + length - 1 - t
         for j, length in enumerate(lengths) for t in range(length)]
    assert a[0] == 0 and degree == 3*k + 12*len(triples)
    b = [(i + 1) % degree for i in range(degree)]
    c = compose(b, a)
    u = compose(a, compose(inverse(b), inverse(c)))
    v = compose(b, compose(inverse(c), inverse(a)))
    assert len(list(orbits(compose(v,u)))) == 1
    assert len(list(orbits(u))) + len(list(orbits(v))) == degree + 1
    rels = return_words(a, [1,-2,-1,-2]) + return_words(a, [2,-1,-2,-1])
    repairs = []
    for cycle in orbits(s):
        for j in cycle[:-1]:
            m = starts[j]
            n = a[m]
            q = next(i for i in (-1, 0, 1, 2) if (i*degree-m-n) % 4 == 0)
            inverse_wrap = [-(degree+1) if q > 0 else degree+1] * abs(q)
            repairs.append([m+1] + inverse_wrap + [-1])
    if local:
        repairs = local_repairs(a, s, starts)
        check_shared_list(a)
    assert len(repairs) == 4*len(triples)
    return degree, rels, repairs


GAP_CHECK = """
Check := function(d,rs,extra,h)
    local f, x, asWord, base, g, corr, repaired, final, target, ab;
    f := FreeGroup(d+1);
    x := GeneratorsOfGroup(f);
    asWord := w -> Product(w,j -> x[AbsInt(j)]^SignInt(j),One(f));
    base := List(rs,asWord);
    g := f/base;
    ab := AbelianInvariants(g);
    if SortedList(ab) <> SortedList(Concatenation([2,2],List([1..4*h],i->0))) then
        Error("original abelianization");
    fi;
    corr := Concatenation(base,List(extra,asWord));
    repaired := Image(IsomorphismSimplifiedFpGroup(f/corr));
    if Size(repaired) <> 8*(d-16*h) then Error("binary dihedral order"); fi;
    final := Image(IsomorphismSimplifiedFpGroup(f/Concatenation(corr,[x[1]^4])));
    target := QuaternionGroup(8);
    if Size(final) <> 8 or IsomorphismGroups(Image(IsomorphismPermGroup(final)),target)=fail then
        Error("exact quaternion quotient");
    fi;
    Print("packets ",d,", abelianization ",ab,", repaired order ",Size(repaired),
          ", with fibre fourth power ",Size(final),"\\n");
end;;
"""


def rank_two_check(a):
    """Use a b^4-tree in the registered subgroup and a b-tree in F(a,b)."""
    degree = len(a)
    ai = inverse(a)
    b = [(p + 1) % degree for p in range(degree)]
    bi = inverse(b)
    v = compose(b, compose(ai, compose(bi, ai)))
    period = gcd(*(len(orbit) for orbit in orbits(v)))
    wrap = degree + 1
    relations = [[wrap] * 4]
    for p in range(degree):
        access = 4 * (p * pow(4, -1, degree) % degree)
        path = [wrap] * (access // degree)
        if p == degree - 1:
            path.append(wrap)
        j = ai[b[p]]
        path.append(-j - 1)
        if j == degree - 1:
            path.append(wrap)
        path.append(b[j] + 1)
        dest = a[b[j]]
        exit_length = 4 * (dest * pow(4, -1, degree) % degree)
        path.extend([-wrap] * (exit_length // degree))
        relations.append(list(reversed(path)))
    relations.extend(return_words(a, [2, -1, -2, -1]))
    return f"""
    f:=FreeGroup({degree+1});; x:=GeneratorsOfGroup(f);;
    rs:=List({relations}, w->Product(w,j->x[AbsInt(j)]^SignInt(j),One(f)));;
    g:=Image(IsomorphismSimplifiedFpGroup(f/rs));;
    target:=DirectProduct(QuaternionGroup(8),CyclicGroup({period}));;
    if Size(g)<>{8*period} or IdGroup(g)<>IdGroup(target) then
        Error("rank-two register quotient");
    fi;
    Print("rank-two register: degree {degree}, gcd {period}, order ",Size(g),"\\n");
    """

if __name__ == "__main__":
    gap = shutil.which("gap")
    if not gap:
        raise SystemExit("GAP is required for the presentation checks.")
    script = GAP_CHECK
    for action in [[0, 1, 3, 4, 2], [1, 2, 0], [2, 3, 4, 0, 1]]:
        script += rank_two_check(action)
    for k, triples in [(3, []), (5, [(0, 4, 2)]), (7, [(1, 6, 3), (0, 2, 4)])]:
        degree, rels, repairs = build(k, triples)
        script += f"Check({degree},{rels},{repairs},{len(triples)});\n"
    for k, triples in [(13, [(4, 8, 12)]), (29, [(4, 8, 16), (12, 24, 28)])]:
        degree, rels, repairs = build(k, triples, local=True)
        script += f"Check({degree},{rels},{repairs},{len(triples)});\n"
    script += 'Print("ALL CHECKS PASSED\\n");\nQUIT;\n'
    result = subprocess.run([gap, "-q", "-b"], input=script, text=True,
                            capture_output=True, check=True)
    if "ALL CHECKS PASSED" not in result.stdout or result.stderr.strip():
        raise SystemExit(result.stdout + result.stderr)
    print(result.stdout.strip())
