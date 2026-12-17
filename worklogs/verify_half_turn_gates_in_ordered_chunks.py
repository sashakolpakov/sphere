"""Check the two half-turn returns and the disjoint signed gate lanes."""

from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from verify_zero_path_pivots_in_the_mirror_bouquet import mirror_bouquet


def half_turn_gates(B, width, split_chunks=False):
    n = len(B)
    if width < 1 or width%2 == 0 or n%width or sorted(B) != list(range(n)):
        raise ValueError('Expected a permutation and a positive odd chunk width dividing its size')
    m, a = 2*n, width//2

    def step(x, offset, size):
        return size*(x//size)+(x+offset)%size

    previous = {v:i for i,v in enumerate(B)}
    p = tuple(step(previous[i], a, width) for i in range(n))
    pinv = {v:i for i,v in enumerate(p)}
    mu = tuple(2*p[i]+1 if phase == 0 else 2*pinv[i]
               for i in range(n) for phase in range(2))
    order = tuple(m-1-v for v in mu)
    original, opposite, _ = mirror_bouquet(order)
    rotation, across = list(original), list(opposite)
    # Entries, signs and rungs use the same dart numbering as mirror_bouquet.
    closing = sorted(range(m), key=order.__getitem__)
    ports = [(s,1) for s in closing] + [(s,-1) for s in range(m)]
    names = [(side,s,sign,role) for side in 'UL' for s,sign in ports for role in 'er']
    dart = {name:x for x,name in enumerate(names)}
    lower, = [list(c) for c in disk_cycles(rotation) if names[c[0]][0] == 'L']

    def original_interval(sign):
        start = next(i for i,x in enumerate(lower)
                     if names[x][2] == sign and names[lower[i-1]][2] != sign)
        return [lower[(start+i)%len(lower)] for i in range(len(lower)//2)]

    negative_lanes, positive_lanes = [], []
    for s in range(m):
        x = len(rotation)
        negative_lanes.append(x)
        positive_lanes.append(x+1)
        names.extend((('N',s,0,'c'),('P',s,0,'c')))
        across.extend((x+1,x))
        rotation.extend((-1,-1))

    def make_cycle(seq):
        for x,y in zip(seq,seq[1:]+seq[:1]):
            rotation[x] = y

    make_cycle(original_interval(-1)+negative_lanes)
    make_cycle(original_interval(1)+[positive_lanes[step(s,width,2*width)]
                                     for s in reversed(range(m))])
    if split_chunks:
        # Further subdivide each disk between adjacent pairs of registered intervals.
        for disk in list(disk_cycles(rotation)):
            pieces = {}
            for x in disk:
                _,s,sign,_ = names[x]
                bank = (mu[s] if sign == 1 else s)//(2*width)
                pieces.setdefault(bank, []).append(x)
            for piece in pieces.values():
                make_cycle(piece)

    upper = [(dart['U',s,1,'e'], dart['U',t,1,'e'])
             for s,t in enumerate(mu) if s < t]
    shifted = tuple(mu[step(s,width,2*width)] for s in range(m))
    returns = list(disk_cycles(shifted))
    lower = [tuple(x for s in orbit for x in (dart['L',s,1,'e'], negative_lanes[s]))
             for orbit in returns]
    signs = tuple(1 if x < y else -1 for x,y in enumerate(across))
    cut_normal_ribbon(rotation, across, signs, upper+lower)
    return rotation, across, names, p, upper, lower, returns


def read_rows(B, width):
    _, _, _, p, _, _, returns = half_turn_gates(B, width)
    n = len(B)
    pinv = {j:i for i,j in enumerate(p)}

    def gate(i):
        return n+1+i//width

    def eps(i):
        return i%width > width//2

    def reduce(seq):
        return freely_reduce(seq, int.__neg__)

    def image(s):
        i,v = divmod(s,2)
        j = pinv[i] if v else i
        x = (j+1,-gate(j)) if eps(j) else (j+1,)
        if v:
            x = inverse_word(x)
        return (*x, gate(i)) if s%(2*width) >= width else x

    def canonical(seq):
        return min(tuple(seq[j:]+seq[:j]) for j in range(len(seq)))

    evens, odds = [], []
    for orbit in returns:
        seq = reduce(x for s in orbit for x in image(s))
        (odds if orbit[0]%2 else evens).append(
            canonical(inverse_word(seq) if orbit[0]%2 else seq))
    expected_even, expected_odd = [], []
    for orbit in disk_cycles(B):
        expected_even.append(canonical(tuple(i+1 for i in orbit)))
        expected_odd.append(canonical(tuple(x for i in orbit for x in (i+1,-gate(i)))))
    assert sorted(evens) == sorted(expected_even)
    assert sorted(odds) == sorted(expected_odd)


def chunk_clocks(clocks):
    width = len(clocks)
    count = len(clocks[0])
    return tuple(width*clocks[r][i]+r for i in range(count) for r in range(width))


if __name__ == '__main__':
    rng = Random(731)
    for width,h in ((3,1),(3,7),(5,4),(7,5)):
        n = width*h
        for _ in range(3):
            B = rng.sample(range(n),n)
            read_rows(B,width)
            half_turn_gates(B,width,True)
        clocks = [list(range(h))]
        for _ in range(width-1):
            clocks.append(rng.sample(range(h),h))
        B = chunk_clocks(clocks)
        read_rows(B,width)
    print('Verified the simultaneous gate lanes and both signed return families in ordered chunks.')
