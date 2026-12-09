#!/usr/bin/env python3
"""Count literal four-port 2+2 patches against the associative grammar.

Boundary port c is the fixed neighbour -1-c.  All isomorphisms must fix
these four ports and the four edge colours. No manifold recognizer is used.
"""
import argparse
import json


def canonical(rows):
    start = next(v for v, row in enumerate(rows) if row[0] == -1)
    old_to_new, queue = {start: 0}, [start]
    for v in queue:
        for w in rows[v]:
            if w >= 0 and w not in old_to_new:
                old_to_new[w] = len(queue)
                queue.append(w)
    assert len(queue) == len(rows)
    return tuple(tuple(w if w < 0 else old_to_new[w] for w in rows[v]) for v in queue)


def expand(rows, v, mate):
    old = rows[v]
    answer = [list(row) for row in rows]
    centre, other = len(rows), len(rows)+1
    answer.extend([[None]*4,[None]*4])
    first = {0,mate}
    for colour in range(4):
        if colour in first:
            answer[other][colour] = centre
            answer[centre][colour] = other
        else:
            w = old[colour]
            answer[other][colour] = w
            if w >= 0:
                answer[w][colour] = other
            answer[v][colour] = centre
            answer[centre][colour] = v
    return canonical(answer)


def grammar_coefficients(limit):
    # Q=z(1+7Q+16Q^2+12Q^3), F=1+3Q.
    q = [0]*(limit+1)
    for n in range(1,limit+1):
        k = n-1
        q[n] = (1 if k == 0 else 0) + 7*q[k]
        q[n] += 16*sum(q[i]*q[k-i] for i in range(k+1))
        q[n] += 12*sum(q[i]*q[j]*q[k-i-j]
                      for i in range(k+1) for j in range(k-i+1))
    return [1]+[3*x for x in q[1:]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-pairs',type=int,default=5)
    args = parser.parse_args()
    expected = grammar_coefficients(args.max_pairs)
    states = {((-1,-2,-3,-4),)}
    result = []
    for level in range(args.max_pairs+1):
        assert len(states) == expected[level], (level,len(states),expected[level])
        result.append({'added_pairs':level,'literal_patches':len(states),
                       'grammar_coefficient':expected[level]})
        print(json.dumps(result[-1]),flush=True)
        if level != args.max_pairs:
            states = {expand(rows,v,mate) for rows in states
                      for v in range(len(rows)) for mate in (1,2,3)}
    print('All literal four-port counts agree with the associative grammar.')


if __name__ == '__main__':
    main()
