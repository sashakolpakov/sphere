"""Erase known clock sites from a plane turn map without its row successor."""

import argparse
import itertools
from collections import Counter
from copy import deepcopy

from verify_cyclic_endpoint_register import feasible
from verify_four_pivot_packet_clock import check


def learn_mates(plus, minus, certificates, seeds):
    """Each certificate row has one designated pivot; the child ports start unpaired."""
    out_at = {edge:ring for ring in plus for edge in ring}
    in_at = {edge:ring for ring in minus for edge in ring}
    mate = {}

    def learn(arrival, departure):
        left, right = in_at[arrival], out_at[departure]
        a, b = left.index(arrival), right.index(departure)
        assert len(left) == len(right)
        for j in range(len(left)):
            i = left[(a+j)%len(left)]
            o = right[(b-j)%len(right)]
            assert i not in mate or mate[i] == o
            mate[i] = o

    for edge in seeds:
        learn(edge,edge)
    outgoing, incoming = certificates
    pending = set(outgoing)
    while pending:
        progress = set()
        for start in pending:
            edge = start
            while edge not in incoming and edge in mate:
                edge = mate[edge]
            if edge in incoming:
                learn(edge,start)
                progress.add(start)
        assert progress
        pending -= progress
    return mate


def inspect(data, back, begin, w, use_macros):
    g = (begin-3)//3
    assert begin == 3*g+3
    initial_size = len(data.rows)
    # Roles are supplied as finite flags on occurrences and on rows.
    optional = set()
    compressed = set()
    for row, (_,_,_,inactive) in zip(data.rows[begin:begin+len(back)],back,strict=True):
        idle = {w(i) for i in inactive}
        optional.update(s for s in row if data.names[s] in idle)
    if use_macros:
        for index in range(begin,begin+len(back)):
            row = data.rows[index]
            # Create nested definitions of arbitrary pinned subwords in this row.
            while True:
                pair = next((row[i:i+2] for i in range(len(row)-1)
                             if row[i] in optional and row[i+1] in optional),None)
                if not pair:
                    break
                optional.difference_update(pair)
                new, = data.replace([(index,pair)])
                optional.add(new)
                compressed.add(index)

    out_at, in_at, prev = {}, {}, {}
    for row in data.rows:
        for s,t in zip(row,row[1:]+row[:1],strict=True):
            out_at[s] = data.names[s]
            in_at[s] = data.names[t]
            prev[t] = s
    plus = list(data.orders.values())
    minus = [[prev[s] for s in ring[::-1]] for ring in plus]
    starts, stops = set(), set()
    for i in range(initial_size,len(data.rows),2):
        uh, ch = data.rows[i:i+2]
        for pivot in (uh[-1],ch[0]):
            starts.add(pivot)
            stops.add(prev[pivot])
    singleton_rows = data.rows[3+g:3+2*g]
    pins = {s for row in singleton_rows for s in row}
    assert len(pins)==g and all(prev[s]==s for s in pins)
    mate = learn_mates(plus,minus,(starts,stops),pins)
    assert all(prev[departing]==arriving for arriving,departing in mate.items())

    # Read only port maps and flags during splicing; do not consult the row successor.
    kept_rows = [row for i,row in enumerate(data.rows[:initial_size]) if i != 1]
    kept = {s for row in kept_rows for s in row if s not in optional}
    skip_in = {prev[s] for s in optional}
    new_edges = {}
    for edge in kept:
        stop = edge
        while stop in skip_in:
            stop = mate[stop]
        new_edges[edge] = (out_at[edge],in_at[stop])
    address = {w(j):2*g+j for j in range(g)}
    template = []
    for row in kept_rows:
        kept_here = [s for s in row if s not in optional]
        for s,t in zip(kept_here,kept_here[1:]+kept_here[:1],strict=True):
            assert new_edges[s] == (data.names[s],data.names[t])
        template.append([address.get(data.names[s],data.names[s]) for s in kept_here])
    degrees = Counter(x for row in template for x in row)
    assert max(degrees.values()) <= 11
    masked_clock = [address[data.names[s]] for s in data.rows[1]]
    return template, masked_clock, len(compressed)


def capture(beta, use_macros):
    saved = []
    def hook(*args):
        data, back, begin, w = args
        saved.append(inspect(deepcopy(data) if use_macros else data,back,begin,w,use_macros))
    check(beta,inspect=hook)
    return saved[0]


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--solver',help='path to the compiled syncplan_link_rotations.cpp')
    args = parser.parse_args()
    for k in range(1,6):
        g = 4*k+1
        bins = [list(range(r,g,4)) for r in range(4)]
        bins[1].reverse()
        bins[3].reverse()
        expected = None
        count = passing = compressed_rows = 0
        for p in itertools.permutations(bins[2]):
            beta = bins[0]+bins[1]+list(p)+bins[3]
            template, clock, _ = capture(beta, False)
            modified, revised_clock, macros = capture(beta, True)
            assert modified == template and revised_clock == clock
            compressed_rows += macros
            if expected is None:
                expected = template
            assert template == expected
            if args.solver:
                passing += feasible(template+[clock],args.solver)
            count += 1
        print('Bin size / inputs / rows with nested unary macros:',k,count,compressed_rows)
        if args.solver:
            assert passing == 0
            print('Synchronized literal delete-all successes:',passing)


if __name__=='__main__':
    run()
