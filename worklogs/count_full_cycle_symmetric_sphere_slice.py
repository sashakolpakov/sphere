"""Count full symmetric sphere completions over (1,delta,v) for the named long cycle."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess

from count_arbitrary_reflection_sphere_sum import primitive_counts
from verify_hamilton_pair_sphere_atoms import cycle_count


def sphere_symmetric_counts(fixed):
    n = len(fixed)
    if n<1 or sorted(fixed)!=list(range(n)):
        raise ValueError("expected a nonempty permutation in one-line notation")
    if cycle_count(fixed)+cycle_count(tuple((i-1)%n for i in fixed))!=n+1:
        return 0,0
    if n<=2:
        return n,n
    profile = primitive_counts(n,tuple(fixed))
    odd_retained = (n-1)%2 or (n-cycle_count(fixed))%2
    candidate = sum(ways for u,ways in profile.items() if odd_retained or (n-u)%2)
    row = str([x+1 for x in fixed])
    program = ('Read("full_cycle_primitive_exceptions.g");;\n'
               f'Print(SpherePrimitiveExceptions(PermList({row}),{n}),"\\n");;\nQUIT;\n')
    result = subprocess.run(["gap","-q","-b"],cwd=Path(__file__).resolve().parent,
                            input=program,text=True,capture_output=True,check=True)
    try:
        exceptions = int(result.stdout.strip())
    except ValueError as err:
        raise RuntimeError(result.stderr or result.stdout) from err
    named = candidate-exceptions
    stabilizer = sum(all(fixed[(i+k)%n]==(v+k)%n for i,v in enumerate(fixed))
                     for k in range(n))
    classes,remainder = divmod(named,stabilizer)
    assert named>=0 and remainder==0
    return named,classes


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("page",type=int,nargs="+",help="one-line images numbered from 1")
    row = tuple(i-1 for i in parser.parse_args().page)
    named,classes = sphere_symmetric_counts(row)
    print(f"{named} named completions, {classes} simultaneous classes")
