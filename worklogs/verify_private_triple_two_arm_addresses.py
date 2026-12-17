"""Trace native port paths without loading the optional group software."""

import ast
from collections import defaultdict
from itertools import permutations
from pathlib import Path


def read_base():
    source = Path(__file__).with_name("verify_fission_table_with_a_square_root.py")
    table, = (
        ast.literal_eval(node.value) for node in ast.parse(source.read_text()).body
        if isinstance(node,ast.Assign) and any(
            isinstance(target,ast.Name) and target.id=="TABLE" for target in node.targets)
    )
    entries = [entry for row in table for entry in (None,*row)]
    entries[4*14+2] = (13,"K")
    occurrences = defaultdict(list)
    for i,entry in enumerate(entries):
        if entry is not None:
            label = entry[0] if isinstance(entry,tuple) else entry
            occurrences[label].append(i)
    rotation = list(range(len(entries)))
    for group in occurrences.values():
        order = sorted(group,key=lambda i:(i%4,i//4))
        for i,j in zip(order,order[1:]+order[:1]):
            rotation[i] = j
    return entries,rotation


def inverse(word):
    return tuple(letter.swapcase() for letter in reversed(word))


def trace():
    entries,rotation = read_base()
    def phase(i):
        return (entries[i][1],) if isinstance(entries[i],tuple) else ()
    def step(i):
        j = rotation[i]
        return j,phase(i)+inverse(phase(j))
    ports = [i for i,e in enumerate(entries) if e is None]
    trans = {}
    for e in (1,3):
        for i in ports:
            j,w = step(i^e)
            while entries[j] is not None:
                j,v = step(j^e)
                w += v
            trans[e,i] = j,w
            trans[-e,j] = i,inverse(w)
    def route(sequence, side, final_rotation):
        i = 0
        word = ()
        visited = []
        for e in sequence:
            i,w = trans[e,i]
            visited.append(i)
            word += w
        i ^= side
        visited.append(i)
        if final_rotation:
            i,w = step(i)
            visited.append(i)
            word += w
        result = []
        for letter in word:
            if letter.upper()=="B":
                continue
            if result and result[-1]==letter.swapcase():
                result.pop()
            else:
                result.append(letter)
        return visited,"".join(result)
    assert route((3,1,-3),1,False) == ([8,4,7,6],"d")
    assert route((3,-1,-3,-1,-3,-1,-3,-1),3,True) == (
        [8,22,21,20,28,24,36,34,33,6],"dAK")


def addresses(sig):
    k = len(sig)
    pi = list(range(3*k))
    for j,s in enumerate(sig):
        a,q,r = 3*j,3*j+1,3*s+2
        pi[a],pi[q],pi[r] = q,r,a
    n = 9*k
    x = [(3*pi[i//3]+(i%3-1)%3+1)%n for i in range(n)]
    D = [-1]*n
    for i in range(n):
        if D[i]>=0:
            continue
        orbit = [i]
        j = x[i]
        while j!=i:
            orbit.append(j)
            j=x[j]
        assert len(orbit)%2
        for m,j in enumerate(orbit):
            D[j]=orbit[(m+(len(orbit)+1)//2)%len(orbit)]
    for j,s in enumerate(sig):
        ref_a = 3*(3*j+1)+1
        ref_b = 3*(3*s+2)+1
        a = D.index(ref_a)
        b = 3*pi.index(ref_b//3)+ref_b%3
        assert (a,b,D[a]) == (9*s+7,9*j+4,b)


if __name__ == "__main__":
    trace()
    for k in (1,3,5):
        for sig in permutations(range(k)):
            addresses(sig)
    print("Both literal port paths and every private address through k=5 verified.")
