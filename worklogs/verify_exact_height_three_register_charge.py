"""Exact augmented switch correction for a four-key child of the height-three source."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

from verify_preferred_register_record_law import keys, leaf, preferred_kernel, solve, two_level_rewards


def occupation(initial, successors):
    states = list(initial)
    seen = set(states)
    transitions = {}
    for s in states:
        transitions[s] = successors(s)
        for t in transitions[s]:
            if t not in seen:
                states.append(t)
                seen.add(t)
    rows = [[F(s == t) - transitions[t].get(s, 0) for t in states] for s in states]
    mass = solve(rows, [initial.get(s, 0) for s in states])
    return dict(zip(states,mass))


def exterior(kernel, q):
    # Conditional scan starting at a boundary zero and stopped geometrically.
    # Return the terminal key and the extreme of the entire segment.
    def successive(s):
        state, high = s
        return {(t, max(high,leaf(t))): (1-q)*p for t,p in kernel[state].items()}
    answer = {}
    for s in keys:
        if leaf(s) == 0:
            mass = occupation({(s,0): F(1)},successive)
            profile = Counter()
            for (t, high), prob in mass.items():
                profile[leaf(t), high] += q*prob
            assert sum(profile.values()) == 1
            answer[s] = profile
    return answer


def gets_marker(left, right, first_uncut, last_uncut, full, lead_three, trail_three):
    first, past_max = left
    last, future_max = right
    prefix = first_uncut and past_max == 1 and (first == 0 or lead_three or (full and future_max == 3))
    suffix = last_uncut and future_max == 1 and (last == 0 or trail_three or (full and past_max == 3))
    return prefix or suffix


def gap_frequency(p,q):
    kernel = preferred_kernel(p)
    reverse = {s: {t: kernel[t][s] for t in keys if s in kernel[t]} for s in keys}
    assert all(sum(row.values()) == 1 for row in reverse.values())
    past, future = exterior(reverse,q), exterior(kernel,q)
    cuts = [(False,q),(True,1-q)] # True means no cut in this gap.
    def extend(s):
        state,first,full,lead,tail = s
        result=Counter()
        for t, prob in kernel[state].items():
            if leaf(t)<2:
                continue
            three=leaf(t)==3
            for keep, weight in cuts:
                all_open=full and keep
                result[t,first,all_open,lead or (three and all_open),three or (tail and keep)] += prob*weight
        return result
    selected=F(0)
    for start, left_profile in past.items():
        initial=Counter()
        for t,prob in kernel[start].items():
            if leaf(t)>=2:
                three=leaf(t)==3
                for keep,weight in cuts:
                    initial[t,keep,keep,keep and three,three]+=prob*weight
        mass=occupation(initial,extend)
        for (s,first,full,lead,tail), current_mass in mass.items():
            for end,prob in kernel[s].items():
                if leaf(end)!=0:
                    continue
                for keep,weight in cuts:
                    selection=sum(a*b for x,a in left_profile.items() for y,b in future[end].items()
                                  if gets_marker(x,y,first,keep,full and keep,lead,tail and keep))
                    selected+=current_mass*prob*weight*selection/len(keys)
    return selected


def finite_test(word, mask):
    # Both outer runs can be treated as bracketed on an artificial full run.
    starts=[0]+[i+1 for i in range(len(word)-1) if mask>>i&1]+[len(word)]
    markers={}
    for a,b in zip(starts,starts[1:]):
        maximum=max(word[a:b])
        for span in (range(a,b),range(b-1,a-1,-1)):
            high=word[span[0]]
            if maximum-high<2:
                continue
            for i,j in zip(span,span[1:]):
                if word[j]>high:
                    if word[i]!=high:
                        markers[min(i,j)]=high
                    high=word[j]
    for part in (0,1):
        real=[i for i,x in enumerate(word) if x//2==part]
        for a,b in zip(real,real[1:]):
            stack=[word[a]]+[markers[j] for j in range(a,b) if j in markers and markers[j]//2==part]+[word[b]]
            extra=sum(x!=y for x,y in zip(stack,stack[1:]))-(word[a]!=word[b])
            expect=False
            if part==0 and b>a+1 and word[a]==word[b]==0:
                lo=max(j for j in starts if j<=a)
                hi=min(j for j in starts if j>b)
                left=word[lo],max(word[lo:a+1])
                right=word[hi-1],max(word[b:hi])
                middle=[j for j in starts if a<j<=b]
                lead=word[a+1:min(middle,default=b+1)]
                tail=word[max(middle,default=a+1):b]
                expect=gets_marker(left,right,a+1 not in middle,b not in middle,not middle,3 in lead,3 in tail)
            assert extra==2*expect, (word,mask,part,a,b,extra,expect)


if __name__ == '__main__':
    for n in (5,6):
        for word in product(range(4),repeat=n):
            for cut in range(1<<(n-1)):
                finite_test(word,cut)
    for p in (F(1,3),F(1,4),F(1,2)):
        gap=gap_frequency(p,p)
        _,R,U=two_level_rewards(p,p)
        extra=2*p*R+2*gap
        assert gap<=2*p*U
        print(f'p={p}, R={R}, paying gaps={gap}, extra={extra}, mean weight={1+3*p+extra}',flush=True)
