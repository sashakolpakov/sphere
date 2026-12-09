"""Necessary cusp-pairing conditions for realizing a link in a closed orientable one-vertex triangulation."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from dessin_census import chart, completion_counts, compatible, cusp_cycles, rooted_maps


def reject_offset(first, other, shift, dart_count):
    """Check that a single cusp pairing is contained in oriented K4 blocks."""
    triangles = {}
    edges = set()
    u = [-1] * dart_count
    for i, x in enumerate(first):
        y = other[(shift-i) % len(other)]
        a,b = sorted((x//3, y//3))
        if a == b:
            return "loop"
        if (a,b) in edges:
            return "parallel"
        edges.add((a,b))
        triangles.setdefault(a,[]).append(b)
        triangles.setdefault(b,[]).append(a)
        u[x],u[y] = y,x
    seen = set()
    for a in triangles:
        if a in seen:
            continue
        stack = [a]
        seen.add(a)
        size = 0
        while stack:
            x = stack.pop()
            size += 1
            if size > 4:
                return "large"
            for y in triangles[x]:
                if y not in seen:
                    stack.append(y)
                    seen.add(y)
    if not compatible(u, first + other):
        return "cubic"
    return None


# Cyclically ordered neighbors of each vertex of an oriented tetrahedron.
TETRAHEDRON = ((1,2,3), (0,3,2), (0,1,3), (0,2,1))


def fits_tetrahedra(u):
    """Embed each component of prescribed dart pairs in an oriented K4."""
    unseen = {dart // 3 for dart in u}
    while unseen:
        root = next(iter(unseen))
        placed = {root: (0, 0)}
        occupied = {0}
        stack = [root]
        while stack:
            triangle = stack.pop()
            unseen.remove(triangle)
            vertex, rotation = placed[triangle]
            for slot in range(3):
                target = u.get(3 * triangle + slot)
                if target is None:
                    continue
                other, other_slot = divmod(target, 3)
                neighbor = TETRAHEDRON[vertex][(slot + rotation) % 3]
                offset = (TETRAHEDRON[neighbor].index(vertex) - other_slot) % 3
                if other in placed:
                    if placed[other] != (neighbor, offset):
                        return False
                else:
                    if neighbor in occupied:
                        return False
                    placed[other] = neighbor, offset
                    occupied.add(neighbor)
                    stack.append(other)
    return True


def supported_partners(cycles):
    """Arc consistency between two pair-and-offset assignments plus matching."""
    options = []
    for i, first in enumerate(cycles):
        for j, other in enumerate(cycles[:i]):
            if len(first) != len(other):
                continue
            for shift in range(len(first)):
                paired = {}
                for k, x in enumerate(first):
                    y = other[(shift - k) % len(first)]
                    paired[x], paired[y] = y, x
                if fits_tetrahedra(paired):
                    options.append(((1 << i) | (1 << j), paired))

    neighbors = [set() for _ in options]
    for i, (ends, paired) in enumerate(options):
        for j in range(i):
            other_ends, other_pairs = options[j]
            if ends & other_ends:
                continue
            if fits_tetrahedra(paired | other_pairs):
                neighbors[i].add(j)
                neighbors[j].add(i)

    all_cusps = (1 << len(cycles)) - 1
    active = set(range(len(options)))
    while active:
        delete = set()
        for i in active:
            supported = options[i][0]
            for j in active & neighbors[i]:
                supported |= options[j][0]
            if supported != all_cusps:
                delete.add(i)
        if not delete:
            break
        active -= delete

    graph = [set() for _ in cycles]
    for i in active:
        bits = options[i][0]
        first = bits & -bits
        a = first.bit_length() - 1
        b = (bits ^ first).bit_length() - 1
        graph[a].add(b)
        graph[b].add(a)
    return has_matching(graph)


def has_matching(adj):
    """Subset DP for tiny censuses. Size > 12 uses polynomial Edmonds matching."""
    n = len(adj)
    if n > 12:
        import networkx as nx
        graph = nx.Graph()
        graph.add_nodes_from(range(n))
        graph.add_edges_from((i,j) for i in range(n) for j in adj[i] if i < j)
        return nx.is_perfect_matching(graph, nx.max_weight_matching(graph,maxcardinality=True))

    @lru_cache(None)
    def check(remaining):
        if not remaining:
            return True
        bit = remaining & -remaining
        i = bit.bit_length() - 1
        return any(remaining & (1<<j) and check(remaining ^ bit ^ (1<<j))
                   for j in adj[i])
    return check((1 << n)-1)


def partner_test(cycles, dart_count):
    bins = defaultdict(list)
    for cycle in cycles:
        bins[len(cycle)].append(cycle)
    graph_ok = cubic_ok = True
    certificate = None
    for width, group in sorted(bins.items()):
        if len(group) % 2:
            return False,False,(width,"parity")
        graph = [set() for cycle in group]
        cubic = [set() for cycle in group]
        offsets = {}
        for i,first in enumerate(group):
            for j in range(i+1,len(group)):
                other = group[j]
                reasons = [reject_offset(first,other,s,dart_count) for s in range(width)]
                if any(r in (None,"cubic") for r in reasons):
                    graph[i].add(j)
                    graph[j].add(i)
                if None in reasons:
                    cubic[i].add(j)
                    cubic[j].add(i)
                offsets[i,j] = reasons
        if not has_matching(graph):
            graph_ok = False
            if certificate is None:
                certificate = (width,group,offsets)
        if not has_matching(cubic):
            cubic_ok = False
    assert not cubic_ok or graph_ok
    return graph_ok, cubic_ok,certificate


def run(n):
    seen = set()
    report = Counter()
    example = None
    survivor = None
    for t in rooted_maps(n):
        if t in seen:
            continue
        cycles = cusp_cycles(t)
        parts = Counter(map(len,cycles))
        if any(k%2 for k in parts.values()):
            continue
        charts = [chart(t,x) for x in range(len(t))]
        seen.update(key for key,_,_ in charts)
        report["parity"] += 1
        weak, strong, cert = partner_test(cycles,len(t))
        report["weak"] += weak
        report["strong"] += strong
        supported = strong and supported_partners(cycles)
        report["pairwise support"] += supported
        if not weak and example is None:
            example = (t, sorted(map(len,cycles)),cert)
        _, fills = completion_counts(t,cycles,charts)
        report["realizable"] += bool(fills)
        report["realizations"] += fills
        assert not fills or supported
        if strong and not fills and survivor is None:
            survivor = (t, sorted(map(len,cycles)))
    print("N",n,dict(report),"rejected example",example,"unrealizable survivor",survivor,flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n",nargs="*",type=int,default=[1,2,3])
    for size in parser.parse_args().n:
        run(size)
