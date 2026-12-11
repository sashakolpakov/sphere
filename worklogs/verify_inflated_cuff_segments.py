"""Match complete threshold-port traces of coarse green segments and their lifts."""
from collections import Counter
from itertools import accumulate
from random import Random

from verify_dual_portal_cocore_words import evaluate
from verify_dynamic_portal_packets import inverse, multiply
from verify_multiband_green_paths import ordered_slots
from verify_single_use_donor_prefixes import donor_words
from verify_two_face_portal_word_certificates import complement, partition_curves


def diagram(outer_order, locals_, suffix=None):
    suffix = suffix or [False] * len(outer_order)
    sizes = [len(q) for q in locals_]
    first = list(accumulate(sizes, initial=0))[:-1]
    ranks = dict(zip(outer_order, accumulate((sizes[j] for j in outer_order), initial=0)))
    p = [ranks[j] + z for j, q in enumerate(locals_) for z in q]
    n = len(p)
    order, original, donors, _ = donor_words(n, p)
    h = len(order)
    genuine = [next(i for i in range(1, h + 1) if original[2*i-1] == (y,)) for y in donors]
    ticket_names = [donors[i+b-1] for i, b in zip(first, sizes)]
    tickets = [((-ticket_names[j-1], t) if j else (t,)) for j, t in enumerate(ticket_names)]
    names = {j: (j,) for j in range(1, h + 1)}
    for j, (i, b) in enumerate(zip(first, sizes)):
        for k in range(b):
            prev = () if k == 0 else (donors[i+k-1],)
            end = tickets[j] if k == b-1 else (donors[i+k],)
            if suffix[j]:
                left = tickets[j] if k == 0 else prev
                right = () if k == b - 1 else (donors[i+k],)
                names[donors[i+k]] = multiply(left, inverse(right))
            else:
                names[donors[i+k]] = multiply(inverse(prev), end)
    words = {l: evaluate(w, names) for l, w in original.items()}
    outer_rank = {j: k for k, j in enumerate(outer_order)}
    strict_rows, inclusive_rows = [], []
    for j, q in enumerate(locals_):
        P = multiply(*(tickets[r] for r in range(j) if outer_rank[r] < outer_rank[j]))
        g_rows, h_rows = [], []
        for k, rank in enumerate(q):
            t = first[j] + k
            g = multiply(*(names[donors[first[j]+a]] for a in range(k) if q[a] < rank))
            hword = multiply(g, names[donors[t]])
            gb, hb = 2*genuine[t]-2, 2*genuine[t]
            Q = multiply(P, tickets[j])
            if suffix[j]:
                assert q[0] == 0
                if k == 0:
                    words[gb] = P
                    tail = multiply(inverse(tickets[j]), hword)
                    words[hb] = (*inverse(tail), *inverse(Q))
                else:
                    words[gb] = (*Q, *multiply(inverse(tickets[j]), g))
                    words[hb] = (*inverse(multiply(inverse(tickets[j]), hword)), *inverse(Q))
            else:
                assert q[-1] == len(q) - 1
                words[gb] = (*P, *g)
                words[hb] = inverse(multiply(P, hword)) if k == len(q)-1 else (*inverse(hword), *inverse(P))
            g_rows.append(gb)
            h_rows.append(hb)
        strict_rows.append(g_rows)
        inclusive_rows.append(h_rows)

    rows, letter = {}, {}
    for b, w in words.items():
        rows[b] = list(range(len(letter), len(letter)+len(w)))
        letter.update(zip(rows[b],w))
    physical_orders = ordered_slots(tuple(range(1,h+1)), tuple(v+1 for v in order))
    faces = [[s for b in physical_orders[0] for s in rows[b]],
             [s for b in reversed(physical_orders[1]) for s in rows[b]]]
    # Rotate the natural face to baseline first for the final residual fill.
    natural = faces[1]
    if rows[0]:
        cut = natural.index(rows[0][0])
        faces[1] = natural[cut:] + natural[:cut]
    families = [[], []]
    used = [set(), set()]
    def fold(side, slots, expected=()):
        stack = []
        for s in slots:
            assert s not in used[side]
            if stack and letter[stack[-1]] == -letter[s]:
                u = stack.pop()
                families[side].append((u, s))
                used[side].update((u, s))
            else:
                stack.append(s)
        assert tuple(letter[s] for s in stack) == expected

    for j, q in enumerate(locals_):
        t0 = first[j]
        g_rows, h_rows = strict_rows[j], inclusive_rows[j]
        P = multiply(*(tickets[r] for r in range(j) if outer_rank[r] < outer_rank[j]))
        d = len(multiply(P, tickets[j])) if suffix[j] else len(P)
        by_rank = sorted(range(len(q)),key=q.__getitem__)
        rep = 0 if suffix[j] else len(q)-1
        for k in range(len(q)):
            if k != rep:
                a = 2*genuine[t0+k]-1
                fold(1,[*rows[g_rows[k]], *rows[a], *rows[h_rows[k]]])
        a = 2*genuine[t0+rep]-1
        if suffix[j]:
            private_size = len(rows[h_rows[rep]]) - d
            if private_size:
                fold(1,[*rows[a][-private_size:], *rows[h_rows[rep]][:private_size]])
        else:
            private_size = len(rows[g_rows[rep]]) - d
            fold(1,[*rows[g_rows[rep]][d:], *rows[a][:private_size]])
        for left,right in zip(by_rank,by_rank[1:]):
            if d:
                fold(0,[*rows[h_rows[left]][-d:], *rows[g_rows[right]][:d]])
        private = []
        for k in by_rank:
            if not suffix[j] or k != rep:
                private.extend(rows[g_rows[k]][d:])
            if suffix[j] or k != rep:
                private.extend(rows[h_rows[k]][:len(rows[h_rows[k]])-d])
        fold(0,private)
        # Terminal neutral donor words occur after the last reservoir and terminal privates.
        terminal = [s for k in range(len(q)) for s in rows[2*(3*n+t0+k)]]
        fold(0, terminal, tickets[j])
    for side in (0,1):
        fold(side, [s for s in faces[side] if s not in used[side]])
    # Check noncrossing directly in both cyclic face orders.
    for side in (0, 1):
        partners = {a: b for pair in families[side] for a, b in (pair, pair[::-1])}
        open_ends = set()
        stack = []
        for slot in faces[side]:
            if slot in open_ends:
                assert stack.pop() == slot
                open_ends.remove(slot)
            else:
                stack.append(partners[slot])
                open_ends.add(partners[slot])
        assert not stack
    circles = partition_curves(rows, families)
    for side in families:
        assert len(side)*2 == len(letter)
    # This checks the full region complement/ribbon rotations of the physical drawing.
    _, _, regions = complement(physical_orders,rows,families)
    assert len(set(circles.values())) - len(regions) + 1 == h

    band = {s:b for b,row in rows.items() for s in row}
    partner = [{s:t for a,b in family for s,t in ((a,b),(b,a))} for family in families]
    chosen = {}
    all_rows = {}
    last_cuff = {}
    for j,q in enumerate(locals_):
        rep = 0 if suffix[j] else len(q) - 1
        last_cuff[genuine[first[j]+rep]] = j+1
        chosen[strict_rows[j][rep]] = 2*j+1
        chosen[inclusive_rows[j][rep]] = 2*j+2
        for b in strict_rows[j] + inclusive_rows[j]:
            all_rows[b] = j
    ticket_id = {t:j for j,t in enumerate(ticket_names)}
    active = {(side,s) for s,b in band.items() if b%2 and abs(letter[s]) in ticket_id for side in (0,1)}
    result = Counter()
    while active:
        side,s = start = min(active)
        active.remove(start)
        def end(side,s):
            return last_cuff[(band[s]+1)//2] if side else 0
        a = end(side,s)
        trace = []
        visits = Counter()
        while True:
            s = partner[side][s]
            if band[s]%2:
                break
            if band[s] in all_rows:
                visits[all_rows[band[s]]] += 1
            if band[s] in chosen:
                trace.append(chosen[band[s]] * (1 if side == 0 else -1))
            side ^= 1
        active.remove((side,s))
        b = end(side,s)
        for j, size in enumerate(sizes):
            strict = sum(abs(v) == 2*j+1 for v in trace)
            inclusive = sum(abs(v) == 2*j+2 for v in trace)
            stretch = inclusive if suffix[j] else strict
            assert visits[j] == strict + inclusive + 2*(size-1)*stretch
        fwd=(a,b,tuple(trace))
        rev=(b,a,tuple(-x for x in reversed(trace)))
        result[ticket_id[abs(letter[s])], min(fwd,rev)] += 1
    return result


if __name__ == '__main__':
    rng=Random(630516)
    count=0
    for m in range(1,7):
        for _ in range(8):
            order = rng.sample(range(m),m)
            sizes = [rng.randint(1,6) for _ in range(m)]
            locals_=[(*rng.sample(range(b-1),b-1),b-1) for b in sizes]
            assert diagram(order,locals_) == diagram(order,[(0,)]*m)
            count += 1
            suffix = [rng.choice([True, False]) for _ in range(m)]
            locals_ = [(0, *rng.sample(range(1, b), b-1)) if suffix[j] else q
                       for j, (b, q) in enumerate(zip(sizes, locals_))]
            assert diagram(order, locals_, suffix) == diagram(order, [(0,)]*m, suffix)
            count += 1
    print(f"{count} native coarse and inflated diagrams have identical signed green traces")
