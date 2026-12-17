"""Build the open width-three clock, a numerical-order cap and its finite gate."""

from collections import defaultdict
from itertools import permutations
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles
from verify_half_turn_gates_in_ordered_chunks import chunk_clocks, half_turn_gates
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from verify_two_matching_batches_on_paired_prisms import cap_batch


def multiply(*words):
    return freely_reduce((x for word in words for x in word), int.__neg__)


def raw_clock(order, width):
    blocks, n = len(order), len(order)*width
    assert blocks >= 3 and width >= 2 and sorted(order) == list(range(blocks))
    orbit = [b*width+t for t in range(width) for b in order]
    successor = dict(zip(orbit, orbit[1:] + orbit[:1]))
    local = [x-x%width+(x+1)%width for x in range(n)]
    B = chunk_clocks((range(n), local, [successor[x] for x in range(n)]))
    rot, pair, names, perm, upper, lower, orbits = half_turn_gates(B, 3)
    pinv = {v:i for i,v in enumerate(perm)}
    prev = {v:i for i,v in enumerate(B)}

    def state(i):
        x, r = divmod(i,3)
        if r == 0 or (r == 1 and x%width == 0) or (r == 2 and x == 0):
            return ()
        return (x+1+(r-1)*n,)

    increments = [multiply(inverse_word(state(prev[i])),state(i)) for i in range(3*n)]
    words = []
    for _, raw, sign, role in names:
        i, odd = divmod(raw,2)
        word = inverse_word(increments[pinv[i]]) if odd else increments[i]
        words.append((word if sign == 1 else inverse_word(word)) if role == 'e' else ())

    rows, location = list(upper), {}
    for cycle, row in zip(orbits,lower):
        if cycle[0]%2 and cycle[0]//2%3 == 2:  # Keep the odd D panel open.
            continue
        for i, raw in enumerate(cycle):
            location[raw] = len(rows),i,cycle[0]
        rows.append(row)
    rot,pair,words,history = cap_batch(rot,pair,words,rows)
    disks = list(disk_cycles(rot))
    owner = {x:j for j,d in enumerate(disks) for x in d}
    ports = {v[:3]:x for x,v in enumerate(history) if isinstance(v,tuple) and v[3] == 1}

    def at(raw, side, turn):
        row,i,_ = location[raw]
        return ports[row,2*i+turn,side]

    def old(dart):
        h = history[dart]
        return names[h] if isinstance(h,int) else None

    def routes(start, end, roles):
        paths = [(start,)]
        for role in roles:
            paths = [(*path,d) for path in paths for d in disks[owner[pair[path[-1]]]]
                     if d != pair[path[-1]] and old(d) is not None and old(d)[3] == role]
        return [(*path,pair[end]) for path in paths if owner[pair[path[-1]]] == owner[pair[end]]]

    def gauge(raw):
        i,odd = divmod(location[raw][2],2)
        return state(pinv[i] if odd else prev[i])

    return rot,pair,words,history,disks,owner,ports,location,at,old,routes,state,gauge


def register_gate(rotation, partner, words, disks, poles, history, offset, gate):
    """Replace the two chosen disk interiors by the literal annulus sectors."""
    rotation,partner,words = list(rotation),list(partner),list(words)
    ends = {}
    size = len(disks[poles[0]])
    assert len(disks[poles[1]]) == size
    for side,pole in enumerate(poles):
        for x in disks[pole]:
            right = len(rotation)
            through,left = right+1,right+2
            rotation[x] = right
            rotation.extend((through,left,x))
            partner.extend((-1,-1,-1))
            words.extend(((),(-gate if side else gate,),()))
            ends[side,history[x][1]] = right,through,left
    for side,pole in enumerate(poles):
        ring = disks[pole]
        for x,y in zip(ring,ring[1:]+ring[:1]):
            i,j = history[x][1],history[y][1]
            v,w = ends[side,i][0],ends[side,j][2]
            partner[v],partner[w] = w,v
            if not side:
                v,w = ends[0,i][1],ends[1,(1-i+offset)%size][1]
                partner[v],partner[w] = w,v
    return rotation,partner,words,ends


def build_joint_clock_cap(order, width):
    k,n = len(order),len(order)*width
    rot,pair,words,hist,disks,owner,ports,location,at,old,routes,state,gauge = raw_clock(order,width)
    poles = (owner[at(4,0,0)],owner[at(1,0,0)])
    def pos(x):
        return location[6*x+4][1]

    dpaths, arows = {},[]
    copies = defaultdict(list)
    for v in range(len(hist)):
        if old(v) is not None:
            copies[old(v)].append(v)
    for x in range(n):
        if x%width == 0:
            continue
        y = x-1
        left = next(row for row in routes(at(6*y+1,0,0),at(6*y+2,1,1),'c')
                    if old(row[1])[:2] == ('N',6*y+1))
        right = next(row for row in routes(at(6*x+2,1,0),at(6*x+4,0,1),'rrcc')
                     if old(row[3])[:2] == ('P',6*x+5) and old(row[4])[:2] == ('N',6*x+4))
        for row,u,v,a,b in ((left,6*y+1,6*y+2,3*y+2,3*y+1),
                            (right,6*x+2,6*x+4,3*x+1,3*x+2)):
            assert multiply(gauge(u),*(words[z] for z in row),inverse_word(gauge(v))) == multiply(state(a),inverse_word(state(b)))
        dpaths[x] = (*left,*right)
        upper = (copies['U',6*x,1,'e'][-1],copies['U',6*x+2,1,'e'][0])
        assert multiply(*(words[z] for z in upper)) == multiply(inverse_word(state(3*y+1)),state(3*x+1))
        arows.append(upper)

    large = hist[at(4,0,0)][0]
    other = hist[at(1,0,0)][0]
    rungs = {t:routes(ports[large,t,0],ports[other,(1-t)%(2*n),0],'rr')[0]
             for t in range(2*n)}
    assert len({multiply(*(words[z] for z in r)) for r in rungs.values()}) == 1
    bridges = []
    for i in range(k-1):
        x=(i+1)*width
        a,b=at(6*x+4,0,1),at(6*(x-1)+4,0,0)
        middle=next(d for d in disks[owner[pair[a]]]
                    if old(d)==('L',6*x,1,'e') and owner[pair[d]]==owner[pair[b]])
        bridges.append((2*pos(x)+1,2*pos(x-1),(a,middle,pair[b])))
    gate = 2*n+2
    rot,pair,words,ends = register_gate(rot,pair,words,disks,poles,hist,2*k,gate)
    drows=[]
    for x,path in dpaths.items():
        through=ends[0,2*pos(x)+1][1]
        assert pair[through]==ends[1,hist[path[0]][1]][1]
        drows.append((*path,through))
    chrono=[]
    for j in reversed(range(k-1)):
        _,t,row = bridges[j]
        if j == 0:
            chrono.extend(row)
            continue
        chrono.extend((*row[:2],*rungs[t][1:]))
        land,dest=(1-t)%(2*n),(-t)%(2*n)
        side=next(d for d in (ends[1,land][0],ends[1,land][2]) if pair[d] in ends[1,dest])
        through=ends[1,dest][1]
        assert pair[through]==ends[0,bridges[j-1][0]][1]
        chrono.extend((side,through))
    # Close the simple open arc with one private 1-handle used just once.
    x,y=chrono[0],pair[chrono[-1]]
    private=len(rot)
    rot.extend((rot[y],rot[x]))
    rot[y],rot[x]=private,private+1
    pair.extend((private+1,private))
    words.extend(((gate+1,),(-gate-1,)))
    chrono.append(private)
    assert len(chrono)==7*k-10 and all(len(row)==10 for row in drows)
    rows=[*arows,*drows,chrono]
    cut_normal_ribbon(rot,pair,[1 if x<y else -1 for x,y in enumerate(pair)],rows)
    return (rot,pair,words,hist),rows,ends,old


def finite_gate(order,width):
    k,n=len(order),len(order)*width
    (rot,pair,words,hist),rows,_,old=build_joint_clock_cap(order,width)
    orbit=[b*width+t for t in range(width) for b in order]
    i=orbit.index(0)
    prev,nxt=orbit[i-1],orbit[(i+1)%n]
    def height(x):
        return (k,)*(x%width) + ((x//width,) if x//width else ())
    subs={x+1:() for x in range(n)}
    subs.update({n+1+x:height(x) for x in range(n)})
    subs[2*n+2]=multiply(inverse_word(height(prev)),(k,),height(nxt))
    subs.update({-v:inverse_word(w) for v,w in list(subs.items())})
    reduced=[multiply(*(subs.get(v,(v,)) for v in word)) for word in words]
    for row in rows[:-1]:
        assert not multiply(*(reduced[x] for x in row))
    chrono=rows[-1]
    prefix=multiply(*(reduced[x] for x in chrono[:-1]))
    reduced[chrono[-1]],reduced[pair[chrono[-1]]]=inverse_word(prefix),prefix
    rot,pair,reduced,source=cap_batch(rot,pair,reduced,rows)
    disks=list(disk_cycles(rot))
    owner={x:i for i,d in enumerate(disks) for x in d}
    number=len(rows)-1
    ports={v[:3]:x for x,v in enumerate(source) if isinstance(v,tuple) and v[-1]==1}
    pins=[]
    for j in range(k-2):
        a,b=ports[number,7*j+1,1],ports[number,7*j+7,1]
        wanted=('L',6*(k-1-j)*width-1,1,'e')
        routes=[(a,d,pair[b]) for d in disks[owner[pair[a]]]
                if isinstance(source[d],int) and source[d]<len(hist)
                and old(source[d])==wanted and owner[pair[d]]==owner[pair[b]]]
        if not routes:
            a,b=b,a
            routes=[(a,d,pair[b]) for d in disks[owner[pair[a]]]
                    if isinstance(source[d],int) and source[d]<len(hist)
                    and old(source[d])==wanted and owner[pair[d]]==owner[pair[b]]]
        row,=routes
        label=k-2-j
        assert not reduced[row[1]]
        assert multiply(reduced[row[-1]],reduced[row[0]]) == (-label,)+(-k,)*width+(label,)
        word=multiply(*(reduced[x] for x in row))
        while len(word)>1 and word[0]==-word[-1]:
            word=word[1:-1]
        assert word in ((k,)*width,(-k,)*width),word
        pins.append(row)
    cut_normal_ribbon(rot,pair,[1 if x<y else -1 for x,y in enumerate(pair)],pins)
    return len(rows)-1,len(chrono),len(pins)


if __name__=='__main__':
    rng=Random(1171)
    cases=[(order,width) for k in (3,4,5) for order in permutations(range(1,k))
           for width in (2,3)]
    cases=[((0,*order),width) for order,width in cases]
    cases.extend((rng.sample(range(k),k),width) for k,width in ((7,5),(9,4),(13,3),(15,2)))
    for order,width in cases:
        finite_gate(order,width)
    print(f'{len(cases)} interval-root tables passed all native rows, chronological caps and gate-power pins.')
