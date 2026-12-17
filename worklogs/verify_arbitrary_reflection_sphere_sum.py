"""Compare complete primitive passports and full-image counts with direct enumeration."""
from collections import Counter

from count_arbitrary_reflection_sphere_sum import primitive_counts, primitive_passports, symmetric_count
from verify_hamilton_pair_sphere_atoms import cycle_count, noncrossing_permutations
from verify_prime_power_noncrossing_sphere_sum import preserves
from verify_two_return_port_order_mass import compose, cycles, inverse


def check_passports(n):
    shift = tuple((*range(1,n),0))
    divisors = [d for d in range(2,n) if n%d==0]
    all_shapes = Counter()
    marginal = Counter()
    for y in noncrossing_permutations(n):
        if any(preserves(y,d) for d in divisors):
            continue
        other = compose(inverse(y), shift)
        passport = (tuple(sorted(map(len,cycles(y)))),tuple(sorted(map(len,cycles(other)))))
        all_shapes[passport] += 1
        marginal[cycle_count(y)] += 1
    assert primitive_passports(n) == all_shapes
    assert primitive_counts(n) == marginal
    print(n, sum(marginal.values()), len(all_shapes))


def check_groups(n):
    import subprocess
    from verify_reflection_monodromy_gap import gap_permutation

    a = tuple(-i % n for i in range(n))
    delta = tuple((*range(1,n),0))
    lines = [f"a:={gap_permutation(a)};; d:={gap_permutation(delta)};; hits:=0;;"]
    for y in noncrossing_permutations(n):
        lines.append(f"if Size(Group(a,d,{gap_permutation(y)}))=Factorial({n}) then hits:=hits+1; fi;")
    lines.append('Print(hits,"\\n");;QUIT;')
    answer = subprocess.run(["gap","-b","-q"],text=True,input="\n".join(lines),
                            capture_output=True,check=True)
    assert int(answer.stdout.strip()) == symmetric_count(n)
    print(n, symmetric_count(n), "full symmetric")


if __name__ == "__main__":
    from count_arbitrary_reflection_sphere_sum import partitions, refined_passports

    assert next(partitions(1500)) == (1,)*1500
    deep_parent = ((1,)*1500,(1500,))
    assert next(refined_passports(deep_parent,2)) == (((1,)*3000,(3000,)),1)
    for degree in range(2,13):
        check_passports(degree)
    for degree in (3,5,7,9):
        check_groups(degree)
