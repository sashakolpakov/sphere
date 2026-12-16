"""Compile dyadic dispatch words and check native rotations, definitions, cost and inverse."""

from dataclasses import dataclass
from itertools import permutations

from verify_adaptive_cycle_certificates import compose
from verify_clock_cycle_substitution import cycles, inverse
from verify_one_cheap_chord_order import toggle
from verify_register_visit_return import circle, move
from verify_smoothing_complete_bigons import planar, rotation


@dataclass
class Read:
    tag: str
    state: tuple
    pieces: list
    protected: list


def runs(cells):
    pieces = []
    for cell in cells:
        if not pieces or pieces[-1][-1] + 1 != cell:
            pieces.append([])
        pieces[-1].append(cell)
    return pieces


def dispatch(order):
    d = len(order)
    cells = [(2*i, 2*i+1) for i in range(d)]
    time = [(2*d+2*i, 2*d+2*i+1) for i in range(d)]
    registered = [4*d] + [x for pair in reversed(time) for x in pair] + [x for pair in cells for x in pair]
    reads = [Read('P', tuple(cells), [], registered)]
    returning = []
    previous = d-1
    for t,j in enumerate(order):
        u, r = cells[j]
        w, z = time[t]
        state = tuple(cells)
        # A is cyclic, so use the numerical cut even when the register boundary moved.
        reads += [Read('A', state, [list(range(d))], []), Read('B', state, [], [w,z,r])]
        others = [(j+q) % d for q in range(1,d)]
        count = (j-previous-1) % d
        prefix = [(previous+q) % d for q in range(1,count+1)]
        returning.append([Read('V',state,runs(others),[z,r]), Read('L',state,runs(prefix),[u])])
        cells[j] = (z,)
        previous = j
    for pair in reversed(returning):
        reads.extend(pair)
    return reads


class Array:
    def __init__(self, reads):
        self.rows, self.names, self.orders = [], [], {}
        self.tokens, self.definitions = {}, []
        for h, read in enumerate(reads):
            row = []
            for piece in read.pieces:
                for i in piece:
                    ids = [self.allocate(x) for x in read.state[i]]
                    self.tokens[h,i,i+1] = ids
                    row.extend(ids)
            row.extend(self.allocate(x) for x in read.protected)
            self.rows.append(row)
            for site in row:
                self.orders.setdefault(self.names[site],[]).append(site)
        self.next_name = len(self.orders)

    def allocate(self, name):
        self.names.append(name)
        return len(self.names)-1

    def replace(self, copies):
        # Each input is a pair (row, sequence of physical occurrence IDs).
        names = [self.names[site] for site in copies[0][1]]
        assert len(set(names)) == len(names)
        c = self.next_name
        helper = c+1
        self.next_name += 2
        definition = [self.allocate(name) for name in names+[helper]]
        ch = [self.allocate(c),self.allocate(helper)]
        new = []
        for h, chosen in copies:
            assert [self.names[site] for site in chosen] == names
            row = self.rows[h]
            start = row.index(chosen[0])
            assert row[start:start+len(chosen)] == chosen
            site = self.allocate(c)
            new.append(site)
            row[start:start+len(chosen)] = [site]
        for j, name in enumerate(names):
            block = [chosen[j] for _, chosen in copies]
            old = self.orders[name]
            start = old.index(block[0])
            old = old[start:]+old[:start]
            assert old[:len(block)] == block
            self.orders[name] = [definition[j]]+old[len(block):]
        self.orders[c] = new+[ch[0]]
        self.orders[helper] = [definition[-1],ch[1]]
        self.rows.extend([definition,ch])
        self.definitions.append((names,c,helper))
        return new

    def permutations(self):
        flat = [x for row in self.rows for x in row]
        names = {site:i for i,site in enumerate(flat)}
        r = rotation([[names[site] for site in order] for order in self.orders.values()])
        f = rotation([[names[site] for site in row] for row in self.rows])
        assert planar(r,compose(inverse(f),compose(r,f)))
        return r, f, names


def compile_nodes(data, reads, lo, hi, owner):
    mid = (lo+hi)//2
    if hi-lo > 1:
        compile_nodes(data,reads,lo,mid,owner)
        compile_nodes(data,reads,mid,hi,owner)
    copies = []

    def flush():
        if copies:
            result = data.replace(copies)
            for (h,_), token in zip(copies,result):
                data.tokens[h,lo,hi] = [token]
            copies.clear()

    for h, read in enumerate(reads):
        if h and reads[h-1].state[lo:hi] != read.state[lo:hi]:
            flush()
        cut = any(lo <= owner.get(x,-1) < hi for x in read.protected)
        cut |= any(lo < gap < hi for piece in read.pieces for gap in (piece[0],piece[-1]+1))
        if cut:
            flush()
        if any(piece[0] <= lo < hi <= piece[-1]+1 for piece in read.pieces):
            tokens = (data.tokens[h,lo,hi] if hi-lo==1 else
                      data.tokens[h,lo,mid]+data.tokens[h,mid,hi])
            copies.append((h,tokens))
        if cut:
            flush()
    flush()


def check_raw_schedule(order, raw):
    """Execute switches on labels, independently of the tree and numeric range representation."""
    d = len(order)
    marker = 4*d
    current = circle(raw[0], marker+1)
    rotor = list(range(2*d))
    ledger = [marker]
    for t, j in enumerate(order):
        u, r = 2*j, 2*j+1
        w, z = 2*d+2*t, 2*d+2*t+1
        boundary = rotor.index(r)
        prefix = rotor[:boundary]
        rotated = rotor[boundary:]+prefix
        split_a, reset = move(current, rotor, rotated, ledger[0])
        split_b, after = move(reset, [w,z,r], [z,r,w], u)
        split_v = toggle(after, [(inverse(reset)[w], r)])
        split_l, restored = move(reset, prefix, prefix, rotated[0])
        assert restored == current
        fwd = 1+2*t
        rev = 1+2*d+2*(d-1-t)
        for snapshot, row in zip((split_a,split_b,split_v,split_l),
                                 (raw[fwd],raw[fwd+1],raw[rev],raw[rev+1])):
            assert len(set(row)) == len(row)
            assert all(snapshot[a] == b for a,b in zip(row,row[1:]+row[:1]))
        current, rotor, ledger = after, rotated[1:-1]+[z], [r,w,u]+ledger


def check(order):
    d = len(order)
    reads = dispatch(order)
    array = Array(reads)
    raw = [[array.names[s] for s in row] for row in array.rows]
    check_raw_schedule(order, raw)
    array.permutations()
    owner = {name: i for i in range(d) for name in (2*i,2*i+1)}
    owner.update({2*d+2*t+1: j for t,j in enumerate(order)})
    compile_nodes(array,reads,0,d,owner)
    r,f,indices = array.permutations()
    owners = {site:i for i,block in enumerate(cycles(r)) for site in block}
    # Check old words by eliminating each helper and recursively decoding each definiens.
    expansions = {i:[i] for i in range(4*d+1)}
    for i, (names,c,helper) in enumerate(array.definitions):
        first, second = array.rows[len(reads)+2*i:len(reads)+2*i+2]
        assert [array.names[j] for j in first] == names+[helper]
        assert [array.names[j] for j in second] == [c,helper]
        expansions[c] = [x for name in names for x in expansions[name]]
    for h, word in enumerate(raw):
        assert [x for j in array.rows[h] for x in expansions[array.names[j]]] == word

    # Recover from the full P and the unordered marked ternary cycles in the physical f.
    marked = {tag:{indices[j] for h,read in enumerate(reads) if read.tag==tag for j in array.rows[h]}
              for tag in ('P','B')}
    layers = {tag:[row for row in cycles(f) if row[0] in mask] for tag,mask in marked.items()}
    p, = layers['P']
    anchor = indices[array.rows[0][0]]  # the permitted choice of cyclic origin
    h = p.index(anchor)
    p = p[h:]+p[:h]
    directory = [4*d]
    for t in reversed(range(d)):
        directory.extend((2*d+2*t, 2*d+2*t+1))
    directory.extend(range(2*d))
    assert len({owners[s] for s in p}) == len(directory)
    names = {owners[s]: name for s,name in zip(p,directory)}
    decoded = {}
    for row in reversed(layers['B']):
        word = {names[owners[s]] for s in row}
        w, = [x for x in word if x>=2*d and x%2==0]
        address, = [x for x in word if x<2*d and x%2==1]
        decoded[(w-2*d)//2] = address//2
    assert tuple(decoded[i] for i in range(d)) == order
    optional = sum(len(row) for row in array.rows[:len(reads)])
    defs = sum(len(names)+3 for names,_,_ in array.definitions)
    assert len(r) == optional+defs
    return sum(map(len,raw)),len(r)


if __name__=='__main__':
    for d in range(2,7):
        costs = [check((*v,d-1)) for v in permutations(range(d-1))]
        a,b = zip(*costs)
        print(d, len(costs), 'raw', min(a), max(a), 'compiled', min(b), max(b), flush=True)
    for d in (16,32,64):
        evens_then_odds = (*range(0,d,2),*range(1,d,2))
        print(d, 'even then odd', *check(evens_then_odds), flush=True)
