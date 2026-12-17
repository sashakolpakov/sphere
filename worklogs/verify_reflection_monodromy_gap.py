"""Compute the monodromy of every reflected sphere completion through 13 sites."""
import subprocess

from verify_reflection_sphere_slice import involutions
from verify_two_return_port_order_mass import compose, cycles


def gap_permutation(p):
    return "PermList(" + str([value+1 for value in p]) + ")"


def count(q):
    a = tuple(-i % q for i in range(q))
    b = tuple((1-i) % q for i in range(q))
    lines = [f"a:={gap_permutation(a)};; b:={gap_permutation(b)};;",
             f"full:=Factorial({q});; counts:=[0,0,0];;"]
    for x in involutions(q):
        if len(cycles(compose(a,x))) + len(cycles(compose(b,x))) == q+1:
            lines.append(f"g:=Size(Group(a,b,{gap_permutation(x)}));; "
                         "if g=full then i:=1; elif 2*g=full then i:=2; else i:=3; fi; "
                         "counts[i]:=counts[i]+1;;")
    lines.append('Print(counts[1]," ",counts[2]," ",counts[3],"\\n");; QUIT;')
    result = subprocess.run(["gap", "-b", "-q"], input="\n".join(lines), text=True,
                            capture_output=True, check=True)
    return tuple(map(int, result.stdout.split()))


if __name__ == "__main__":
    fixtures = {5: (4,3,3), 7: (32,0,3), 9: (48,60,18), 11: (459,0,3), 13: (792,921,3)}
    for sites, expected in fixtures.items():
        result = count(sites)
        assert result == expected, (sites, result)
        print(sites, result)
