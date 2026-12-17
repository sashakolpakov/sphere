"""Based free words for every sheet edge of a punctured permutation colour chain."""

from collections import defaultdict, deque
from itertools import count

from cut_registered_corner_ribbon import disk_cycles
from verify_chronological_cap_for_interval_roots import multiply
from verify_free_ranks_of_permutation_colour_chains import orbits
from verify_primitive_ribbon_fillings import inverse_word


def signed_value(words, edge):
    return words[edge] if edge > 0 else inverse_word(words[-edge])


def local_voltages(P, Q, stage, generators):
    """Use a primal tree and a dual tree to the puncture of each joint orbit."""
    k = len(P)
    adjacency = defaultdict(list)
    faces = []
    for colour, perm in enumerate((P, Q)):
        for i, target in enumerate(perm):
            edge = colour*k+i+1
            adjacency[i].append((edge,target))
            adjacency[target].append((-edge,i))
        faces.extend(tuple(-(colour*k+i+1) for i in reversed(c)) for c in disk_cycles(perm))

    parts = orbits(P,Q)
    first = {min(part) for part in parts}
    punctures = set()
    for circle in disk_cycles([Q[P[i]] for i in range(k)]):
        if first.intersection(circle):
            punctures.add(len(faces))
        faces.append(tuple(edge for i in circle for edge in (i+1,k+P[i]+1)))

    component = {}
    primal = set()
    for j, part in enumerate(parts):
        queue = [min(part)]
        component[queue[0]] = (stage,j)
        for i in queue:
            for edge,target in adjacency[i]:
                if target not in component:
                    primal.add(abs(edge))
                    component[target] = (stage,j)
                    queue.append(target)

    sides = defaultdict(list)
    for j, face in enumerate(faces):
        for edge in face:
            sides[abs(edge)].append(j)
    dual = defaultdict(list)
    for edge, (left,right) in sides.items():
        if edge not in primal:
            dual[left].append((right,edge))
            dual[right].append((left,edge))
    queue = sorted(punctures)
    reached = set(queue)
    parent = {}
    for j in queue:
        for other,edge in dual[j]:
            if other not in reached:
                reached.add(other)
                parent[other] = edge
                queue.append(other)
    assert len(reached)==len(faces)
    pivots = set(parent.values())
    words = {edge:() for edge in primal}
    words.update({edge:(next(generators),) for edge in sides.keys()-primal-pivots})
    for j in reversed(queue):
        if j in punctures:
            continue
        edge, row = parent[j], faces[j]
        at = next(i for i,z in enumerate(row) if abs(z)==edge)
        tail = multiply(*(signed_value(words,z) for z in row[at+1:]+row[:at]))
        words[edge] = inverse_word(tail) if row[at]>0 else tail
    assert all(not multiply(*(signed_value(words,z) for z in face))
               for j,face in enumerate(faces) if j not in punctures)
    return component,words


def increment_words(interior):
    """Return the native increments in a free basis, with physical role numbers."""
    width = len(interior)+2
    k = len(interior[0])
    if width%2==0 or any(sorted(p)!=list(range(k)) for p in interior):
        raise ValueError('Expected an odd number of permutations on the same sheets')
    colours = [list(range(k)),*interior,[(i-1)%k for i in range(k)]]
    basis = count(1)
    pieces = [local_voltages(p,q,j,basis) for j,(p,q) in
              enumerate(zip(colours,colours[1:]))]
    parent = {}

    def root(x):
        parent.setdefault(x,x)
        while parent[x]!=x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    crossing = {}
    for j in range(1,width-1):
        left, lw = pieces[j-1]
        right, rw = pieces[j]
        for disk in disk_cycles(colours[j]):
            p,q = root(left[disk[0]]),root(right[disk[0]])
            bridge = (next(basis),) if p==q else ()
            parent[p] = q
            left_prefix,right_prefix = (),()
            for i in disk:
                crossing[j,i] = multiply(inverse_word(left_prefix),bridge,right_prefix)
                left_prefix = multiply(left_prefix,lw[k+i+1])
                right_prefix = multiply(right_prefix,rw[i+1])
            assert not left_prefix and not right_prefix

    transports = {}
    sheet,prefix = 0,()
    for _ in range(k):
        transports[width-2,sheet] = prefix
        prefix = multiply(prefix,pieces[-1][1][k+sheet+1])
        sheet = colours[-1][sheet]
    assert sheet==0 and not prefix
    for j in reversed(range(1,width-1)):
        for i in range(k):
            transports[j-1,i] = multiply(transports[j,i],inverse_word(crossing[j,i]))

    increments = {}
    for j,perm in enumerate(colours):
        role = (j*(width//2+1))%width
        stage = min(j,width-2)
        offset = k if j==width-1 else 0
        for i,target in enumerate(perm):
            value = multiply(transports[stage,i],pieces[stage][1][offset+i+1],
                             inverse_word(transports[stage,target]))
            if 0<j<width-1:
                assert value==multiply(transports[stage-1,i],pieces[stage-1][1][k+i+1],
                                       inverse_word(transports[stage-1,target]))
            if j in (0,width-1):
                assert not value
            increments[width*i+role+1] = inverse_word(value)
    return increments,next(basis)-1


def generates_free_group(words, rank):
    """Fold based loops and test for every one-letter loop at the basepoint."""
    graph = defaultdict(dict)
    parent = {}
    conflicts = deque()
    vertices = count(1)

    def root(x):
        parent.setdefault(x,x)
        while parent[x]!=x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def identify(a,b):
        a,b = root(a),root(b)
        if a==b:
            return
        if len(graph[a])<len(graph[b]):
            a,b = b,a
        parent[b] = a
        for letter,target in graph.pop(b,{}).items():
            if letter in graph[a]:
                conflicts.append((graph[a][letter],target))
            else:
                graph[a][letter] = target

    for word in words:
        at = root(0)
        for letter in word:
            if letter not in graph[at]:
                target = next(vertices)
                graph[at][letter] = target
                graph[target][-letter] = at
            at = root(graph[at][letter])
        conflicts.append((at,0))
        while conflicts:
            identify(*conflicts.popleft())
    at = root(0)
    return all(letter in graph[at] and root(graph[at][letter])==at
               for letter in range(1,rank+1))


if __name__=='__main__':
    from random import Random
    from verify_free_ranks_of_permutation_colour_chains import check

    rng = Random(422)
    tests = [[rng.sample(range(k),k) for _ in range(d)]
             for k,d in ((4,1),(9,1),(5,3),(13,3),(6,5)) for _ in range(5)]
    for table in tests:
        words,rank = increment_words(table)
        assert rank==check(table)[0] and generates_free_group(words.values(),rank)
    assert not generates_free_group([(1,), (2,1,2,-1,-2)],2)
    print(f'{len(tests)} exact based surface and disk registrations verified.')
