"""Test adjacency when a bookend's distinct first-hit chunks have different defining rows."""
from collections import Counter
from random import Random

from verify_multivisit_register_crossings import verify
from verify_renewed_register_cells import check,restricted_orders


def test(seq,split):
    return check(tuple(seq),False,True,compiler=lambda *args:verify(*args,split,share_records=True))


if __name__=='__main__':
    totals=Counter()
    for g,b in ((1,1),(1,2),(2,2),(2,3),(3,2),(3,3),(4,2)):
        for order in restricted_orders(g,b):
            for split in range(1,g+1):
                totals.update(test(order,split))
    print('All small schedules and separators:',dict(totals),flush=True)
    for g in (8,12,24):
        rng=Random(80+g)
        choices=list(range(g-1))*3
        rng.shuffle(choices)
        star=[a for x in choices for a in (g-1,x)]+[g-1]
        print('Star register:',g,len(star),dict(test(star,g//2)),flush=True)
