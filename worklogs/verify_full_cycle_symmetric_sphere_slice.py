"""Compare the fixed-page recurrence and subgroup filter to direct inventories."""
from collections import Counter
import subprocess

from count_arbitrary_reflection_sphere_sum import primitive_counts
from count_full_cycle_symmetric_sphere_slice import sphere_symmetric_counts
from verify_hamilton_pair_sphere_atoms import cycle_count, noncrossing_permutations
from verify_prime_power_noncrossing_sphere_sum import preserves
from verify_reflection_monodromy_gap import gap_permutation


def check_blocks(n):
    pages = noncrossing_permutations(n)
    for fixed in pages:
        moduli = [d for d in range(2,n) if n%d==0 and preserves(fixed,d)]
        actual = Counter(cycle_count(y) for y in pages if all(not preserves(y,d) for d in moduli))
        assert actual == primitive_counts(n,fixed)


def check_groups(n, indices):
    pages = noncrossing_permutations(n)
    shift = tuple((*range(1,n),0))
    for index in indices:
        v = pages[index]
        lines = [f"d:={gap_permutation(shift)};; v:={gap_permutation(v)};; hits:=0;;"]
        for y in pages:
            lines.append(f"if Size(Group(d,v,{gap_permutation(y)}))=Factorial({n}) then hits:=hits+1; fi;")
        lines.append('Print(hits,"\\n");;QUIT;')
        result = subprocess.run(["gap","-b","-q"],text=True,input="\n".join(lines),
                                capture_output=True,check=True)
        named, classes = sphere_symmetric_counts(v)
        rotations = sum(all(v[(k+i)%n]==(v[i]+k)%n for i in range(n)) for k in range(n))
        assert named == int(result.stdout.strip()) == classes*rotations
        print(n,index,named,classes)


if __name__ == "__main__":
    for degree in range(3,7):
        check_blocks(degree)
    for degree in (5,6,7,8,9):
        check_groups(degree,(0,1,17))
