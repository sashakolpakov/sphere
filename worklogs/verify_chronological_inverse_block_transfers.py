"""Read the inverse block permutation on the two sides of one chronological cap."""

from random import Random
from itertools import permutations

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles
from verify_chronological_cap_for_interval_roots import build_joint_clock_cap, multiply
from verify_primitive_ribbon_fillings import inverse_word
from verify_two_matching_batches_on_paired_prisms import cap_batch


def cyclic_gate_reduce(word, gate, width):
    """Normal form in F(block heights) * C_width."""
    stack = []
    for x in word:
        if abs(x) == gate:
            power = 1 if x > 0 else -1
            if stack and stack[-1][0] == gate:
                power += stack.pop()[1]
            if power % width:
                stack.append((gate, power % width))
        elif stack and stack[-1][0] == -x:
            stack.pop()
        else:
            stack.append((x,1))
    return tuple(x for x,power in stack for _ in range(power))


def numerical_fan(rotation, partner, words, face):
    """Add the spokes of one flat numerical polygon with their exact prefix gauges."""
    f,q,w = list(rotation),list(partner),list(words)
    inside = []
    prefix = ()
    for x in face:
        prefix = multiply(prefix,words[x])
        a = partner[x]
        old = rotation[a]
        z = len(f)
        f[a] = z
        f.extend((old,-1))
        q.extend((z+1,z))
        w.extend((inverse_word(prefix),prefix))
        inside.append(z+1)
    assert not prefix
    for j,v in enumerate(inside):
        f[v] = inside[j-1]
    return f,q,w,inside


def block_transfers(order, width):
    k,n = len(order),len(order)*width
    (f,q,w,history),rows,_,old = build_joint_clock_cap(order,width)
    orbit = [b*width+t for t in range(width) for b in order]
    at0 = orbit.index(0)

    def height(x):
        return (k,)*(x%width) + ((x//width,) if x//width else ())

    sub = {x+1:() for x in range(n)}
    sub.update({n+1+x:height(x) for x in range(n)})
    sub[2*n+2] = multiply(inverse_word(height(orbit[at0-1])), (k,), height(orbit[(at0+1)%n]))
    sub.update({-x:inverse_word(word) for x,word in list(sub.items())})
    words = [multiply(*(sub.get(x,(x,)) for x in wd)) for wd in w]
    chrono = rows[-1]
    prefix = multiply(*(words[x] for x in chrono[:-1]))
    words[chrono[-1]],words[q[chrono[-1]]] = inverse_word(prefix),prefix

    face, = [c for c in disk_cycles([f[y] for y in q])
             if len(c)==4*n+8 and all(x<len(history) for x in c)]
    f,q,words,inside = numerical_fan(f,q,words,face)
    f,q,words,source = cap_batch(f,q,words,rows)
    caps = {v[:3]:x for x,v in enumerate(source) if isinstance(v,tuple) and v[3]==1}
    disks = list(disk_cycles(f))
    owner = {x:i for i,d in enumerate(disks) for x in d}
    radial = disks[owner[source.index(inside[0])]]
    rpos = {x:i for i,x in enumerate(radial)}
    pos = {b:i for i,b in enumerate(order)}
    number = len(rows)-1
    bands = {}
    for x,v in enumerate(source):
        if isinstance(v,int) and v<len(history) and old(v) is not None:
            bands.setdefault(old(v),[]).append(x)

    def read(path):
        return cyclic_gate_reduce(multiply(*(words[v] for v in path)),k,width)

    zeros,signed = {},{}
    for y in range(1,k):
        turn = 7*(k-1-y)
        front = q[caps[number,turn,0]]
        back = q[caps[number,turn,1]]
        eps = int(pos[y]==k-1)
        b = order[(pos[y]+1)%k]
        x = b*width+eps
        zeros[y] = next((start,front) for start in radial if owner[q[start]]==owner[front])
        if b == 0:
            continue
        opts = [(start,mid,back) for mid in bands['L',6*x+4,-1,'e']
                         if owner[q[mid]]==owner[back] for start in radial
                         if owner[q[start]]==owner[mid]]
        assert opts,(order,width,y,b,x,turn)
        signed[y] = opts[0]
    gauge, = set(read(row) for row in zeros.values())
    routes = {}
    for y,row in signed.items():
        b = order[(pos[y]+1)%k]
        eps = int(pos[y]==k-1)
        wanted = ((-b,) if b else ()) + (-k,)*eps + (y,)
        assert cyclic_gate_reduce((*read(row),*inverse_word(gauge)),k,width) == cyclic_gate_reduce(wanted,k,width)
        if b:
            origin = zeros[b]
            assert (rpos[origin[0]]-rpos[row[0]]) % len(radial) == 1+2*eps
            routes[b] = tuple(q[z] for z in reversed(origin))+row

    used,turns = set(),{}
    for path in routes.values():
        for x in path:
            assert x not in used and q[x] not in used
            used.add(x)
        for x,y in zip(path,path[1:]):
            arrival = q[x]
            assert owner[arrival]==owner[y]
            turns[arrival],turns[y] = y,arrival
    for disk in disks:
        where = {x:i for i,x in enumerate(disk)}
        stack = []
        for i,x in enumerate(disk):
            if x in turns:
                j = where[turns[x]]
                if j>i:
                    stack.append(j)
                else:
                    assert stack.pop()==i
        assert not stack
    # Check which paths survive in the large back sector after a gate-power pin.
    a,b = caps[number,1,1],caps[number,7,1]
    middle = bands['L',6*(k-1)*width-1,1,'e']
    pin, = [(u,m,q[v]) for u,v in ((a,b),(b,a)) for m in middle
            if owner[q[u]]==owner[m] and owner[q[m]]==owner[q[v]]]
    assert not read(pin)
    signs = [1 if x<y else -1 for x,y in enumerate(q)]
    cut,across,_,orig = cut_normal_ribbon(f,q,signs,[pin])
    dsks = list(disk_cycles(cut))
    disk = {v:i for i,d in enumerate(dsks) for v in d}
    cp = {}
    for x,v in enumerate(orig):
        cp.setdefault(v,[]).append(x)
    sectors = [i for i,d in enumerate(dsks) if owner[orig[d[0]]]==owner[b]]
    main = max(sectors,key=lambda i:len(dsks[i]))
    kept = 0
    for path in routes.values():
        lifts = [(x,) for x in cp[path[0]]]
        for v in path[1:]:
            lifts = [(*ds,z) for ds in lifts for z in cp[v] if disk[across[ds[-1]]]==disk[z]]
        if any(disk[across[ds[-1]]]==main for ds in lifts):
            kept += 1
    assert kept >= len(routes)-2, (order,width,kept)
    return len(routes)


if __name__ == '__main__':
    rng = Random(79191)
    cases = [(order,L) for k in (3,4) for order in permutations(range(k)) for L in (2,3)]
    cases.extend((rng.sample(range(k),k),L) for k,L in ((5,2),(7,5),(9,3)))
    for order,L in cases:
        assert block_transfers(order,L) == len(order)-2
    print(f'Checked five-band transfers, both cyclic orders and the phase correction on {len(cases)} charts.')
