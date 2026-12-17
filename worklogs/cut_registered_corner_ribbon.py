"""Cut a signed oriented corner ribbon along disjoint specified normal curves.

A directed visit x traverses the band to q[x].  The following visit starts
in the same F-disk as q[x].  F gives the positive boundary order of each disk.
"""


def disk_cycles(rotation):
    seen = set()
    for start in range(len(rotation)):
        if start in seen:
            continue
        cycle = []
        x = start
        while x not in seen:
            seen.add(x)
            cycle.append(x)
            x = rotation[x]
        if x != start:
            raise ValueError("The disk successor is not a permutation")
        yield cycle


def cut_normal_ribbon(rotation, partner, labels, curves, provenance=None):
    """Return (new_rotation, new_partner, new_labels, original_dart_at_new).

    No band can occur twice in this simultaneous input.  For parallel copies
    or curves sharing a band, first cut along one curve and specify the
    subsequent visits on the surviving sides.  The returned provenance can
    be passed back to this function so a sequence of cuts retains its labels
    on the original ribbon.  All retained sides have traversal cost one if
    the original bands have unit cost.
    """
    size = len(rotation)
    if len(partner) != size or len(labels) != size:
        raise ValueError("Ribbon tables have inconsistent sizes")
    if provenance is None:
        provenance = range(size)
    if len(provenance) != size:
        raise ValueError("The provenance table has the wrong length")

    disks = list(disk_cycles(rotation))
    owner = {x: i for i, face in enumerate(disks) for x in face}
    arc = {}
    for curve in curves:
        curve = tuple(curve)
        if not curve:
            raise ValueError("An empty list is not a normal curve")
        for i, x in enumerate(curve):
            y = partner[x]
            z = curve[(i+1) % len(curve)]
            if x == y or partner[y] != x:
                raise ValueError("A used band lacks its opposite end")
            if y == z:
                raise ValueError("A visit immediately retraces its incoming band")
            if owner[y] != owner[z]:
                raise ValueError("A disk arc connects different disk components")
            if y in arc or z in arc:
                raise ValueError("Input curves reuse a band or a disk port")
            arc[y], arc[z] = z, y

    for face in disks:
        pos = {x: i for i, x in enumerate(face)}
        stack = []
        for i, x in enumerate(face):
            if x not in arc:
                continue
            j = pos[arc[x]]
            if i < j:
                stack.append(j)
            elif not stack or stack.pop() != i:
                raise ValueError("Disk arcs have interleaved ends")

    first, last, source = [], [], []
    for x in range(size):
        first.append(len(source))
        source.append(x)
        if x in arc:
            source.append(x)
        last.append(len(source)-1)

    f, q = [0]*len(source), [0]*len(source)
    for x in range(size):
        y = partner[x]
        if x == y or partner[y] != x or labels[x] != -labels[y]:
            raise ValueError("The partner table is not a signed band pairing")
        f[last[x]] = first[rotation[x]]
        q[first[x]] = last[y]
        if x in arc:
            f[first[x]] = last[arc[x]]
            q[last[x]] = first[y]

    return (tuple(f), tuple(q), tuple(labels[x] for x in source),
            tuple(provenance[x] for x in source))


def shortest_binary_voltage_curve(rotation, partner, dart_voltages):
    """Find a shortest simple closed band walk of nonzero binary voltage.

    Each dart carries a nonnegative integer bit mask, shared by its partner.
    The result is a tuple of directed source darts accepted by cut_normal_ribbon.
    Return the empty tuple if every closed walk has zero voltage.
    """
    from collections import deque

    disks = list(disk_cycles(rotation))
    owner = {x: i for i, face in enumerate(disks) for x in face}
    edges = [[(x, owner[partner[x]]) for x in face] for face in disks]
    best = ()
    for root in range(len(disks)):
        dist = [-1]*len(disks)
        voltage = [0]*len(disks)
        parent = [-1]*len(disks)
        dist[root] = 0
        pending = deque([root])
        while pending:
            u = pending.popleft()
            if best and 2*dist[u] > len(best):
                continue
            for x, v in edges[u]:
                other = voltage[u] ^ dart_voltages[x]
                if dist[v] == -1:
                    dist[v] = dist[u]+1
                    parent[v] = x
                    voltage[v] = other
                    pending.append(v)
                    continue
                if other == voltage[v]:
                    continue
                if best and dist[u]+1+dist[v] >= len(best):
                    continue
                left, right = [], []
                a, b = u, v
                while dist[a] > dist[b]:
                    y = parent[a]
                    left.append(y)
                    a = owner[y]
                while dist[b] > dist[a]:
                    y = parent[b]
                    right.append(partner[y])
                    b = owner[y]
                while a != b:
                    y, z = parent[a], parent[b]
                    left.append(y)
                    right.append(partner[z])
                    a, b = owner[y], owner[z]
                best = (*reversed(left), x, *right)
                if len(best) == 1:
                    return best
    return best
