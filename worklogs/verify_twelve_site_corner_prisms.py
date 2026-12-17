"""Check signed prism relations and the open corner paths before exterior caps."""
from collections import Counter
from random import Random

from verify_prism_registrations_from_trivalent_maps import signature
from verify_reversing_cycle_registrations import compose, cycles, inverse, signed_words


def prism_edges(r):
    n = len(r)
    old = [-1]*(6*n)

    def pair(i,j):
        assert old[i] == old[j] == -1
        old[i],old[j] = j,i

    for i in range(n):
        pair(3*i+2,3*r[i])
        pair(3*(n+i),3*(n+r[i])+2)
        pair(3*i+1,3*(n+i)+1)
    return tuple(old)


def registration(sigma):
    n = len(sigma)
    a = tuple(3*i+(k+1)%3 for i in range(2*n) for k in range(3))
    p = [-1]*(6*n)
    labels = [0]*(6*n)
    for i,j in enumerate(sigma):
        for k in range(3):
            x,y = 3*i+k,3*(n+j)+(-k)%3
            p[x],p[y] = y,x
            labels[x],labels[y] = i+1,-i-1
    return compose(inverse(a),p),tuple(p),labels


def maps(pi):
    m = len(pi)
    tau = tuple(3*(i//3)+(i+1)%3 for i in range(m))
    tau_inv = inverse(tau)
    r = (tuple(2*m+i for i in range(m)) + tuple(range(m)) +
         tuple(3*m+tau_inv[i] for i in range(m)) + tuple(m+i for i in range(m)))
    sigma = (tuple(2*m+i for i in range(m)) + tuple(pi) +
             tuple(m+i for i in inverse(pi)) + tuple(3*m+tau[i] for i in range(m)))
    return tau,r,sigma


def verify(pi):
    m = len(pi)
    tau,r,sigma = maps(pi)
    n = len(r)
    b = prism_edges(r)
    q,p,labels = registration(sigma)
    old = signed_words(b,p,labels)
    assert set(map(len,cycles(r))) == {12}
    old_predicted = []
    tau_inv = inverse(tau)
    for i in range(m):
        ai,bi,ci,di = i+1,m+i+1,2*m+i+1,3*m+i+1
        ap,cp = pi[i]+1,2*m+pi[i]+1
        old_predicted.append((ap,cp,-(3*m+tau_inv[i]+1),ci,m+pi.index(i)+1,-cp))
        old_predicted.append((bi,ap,-bi,di,3*m+tau[i]+1,-ai))
    wanted = Counter(map(signature,old_predicted))
    assert Counter(map(signature,old)) == Counter({key:2*v for key,v in wanted.items()})

    # The endpoint corner foliation has this fixed drawing in every prism square.
    corner = [-1]*(6*n)
    pins = []
    def pair(i,j):
        assert corner[i] == corner[j] == -1
        corner[i],corner[j] = j,i

    for i in range(n):
        t,rt = 3*i+1,3*r[i]
        rb,bb = 3*(n+r[i])+1,3*(n+i)
        if i < m:
            assert q[t] == rb
            pair(t,rb)
            pins.append(labels[t])
        elif 2*m <= i < 3*m:
            pair(t,bb)
            pair(rt,rb)
        else:
            pair(t,rt)
            pair(rb,bb)
    assert pins == list(range(1,m+1))

    def reduced_involutions(items):
        word = []
        for item in items:
            if word and word[-1] == item:
                word.pop()
            else:
                word.append(item)
        return tuple(word)

    free_product_images = []
    for i in range(n):
        j = i % m
        if i < m:
            image = ()
        elif i < 2*m:
            image = reduced_involutions((j//3,pi[j]//3))
        elif i < 3*m:
            image = (pi[j]//3,)
        else:
            image = (j//3,)
        free_product_images.append(image)

    potential = {}
    for i in range(n):
        j = i % m
        potential[3*i+2] = ()
        potential[3*(n+i)+2] = (j//3,)
        t,rt = 3*i+1,3*r[i]
        rb,bb = 3*(n+r[i])+1,3*(n+i)
        if i < m:
            potential[t] = potential[rb] = potential[rt] = ()
            potential[bb] = reduced_involutions((pi[j]//3,j//3))
        else:
            value = () if 2*m <= i < 3*m else (j//3,)
            for dart in (t,rt,rb,bb):
                potential[dart] = value
    for i in range(3*n):
        value = reduced_involutions((*reversed(potential[i]), *potential[q[i]]))
        assert value == free_product_images[i//3]

    def follow(start):
        i = start
        letters = []
        while True:
            letters.append(labels[i])
            j = q[i]
            if corner[j] == -1:
                return j,letters
            i = corner[j]

    def projected(raw):
        word = []
        for x in raw:
            i = abs(x)-1
            if m <= i < 2*m:
                new = -(pi[(i-m)]+1)
            elif 2*m <= i < 3*m:
                new = i-2*m+1
            else:
                continue
            new = new if x>0 else -new
            if word and word[-1] == -new:
                word.pop()
            else:
                word.append(new)
        return word

    for j in range(m):
        for bank in (0,n):
            end,raw = follow(3*(bank+j)+2)
            assert end == 3*(bank+3*m+tau_inv[pi[j]])+2
            assert projected(raw) == [j+1]
        end,raw = follow(3*(2*m+j)+2)
        assert end == 3*(n+2*m+j)+2
        assert projected(raw) == [j+1,pi[j]+1]


if __name__ == '__main__':
    rng = Random(1583)
    count = 0
    for m in range(6,61,6):
        for _ in range(25):
            sites = list(range(m))
            rng.shuffle(sites)
            pi = [0]*m
            for i,j in zip(sites[::2],sites[1::2]):
                pi[i],pi[j] = j,i
            verify(tuple(pi))
            count += 1
    print(f"Verified relators, physical units and all three path transfers on {count} registrations")
