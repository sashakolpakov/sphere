"""Exact sphere sum for two cycles whose two common entries are consecutive."""
from argparse import ArgumentParser
from math import comb


def product_coefficient(degree, a, b, sign):
    """Coefficient of u**degree in (1+u)**a (sign+u)**b."""
    return sum(comb(a,i)*comb(b,degree-i)*sign**(b-degree+i)
               for i in range(max(0,degree-b),min(a,degree)+1))


def disk_power(degree, k, sign):
    if degree == 0:
        return 1
    return k*product_coefficient(degree-1,degree+k-1,degree,sign)//degree


def fan(h, anchors, sign):
    if h == 0:
        return 1
    first = product_coefficient(h-1,h,h+anchors,sign)
    second = product_coefficient(h-1,h+1,h+anchors-1,sign)
    return sign**anchors*(first+anchors*second)//h


def split_count(m,h,sign):
    single = fan(h,1,sign)
    total = 0
    for s in range(2,m+1):
        gaps = disk_power(m-s,s-1,sign)
        total += gaps*(sign*single+(s-1)*fan(h,s,sign))
    return total


def overlap_counts(m,h):
    if m < 3 or h < 1:
        raise ValueError("expected moving length m>=3 and h>=1 fixed sheets")
    total = split_count(m,h,1)
    signed = (-1)**(m+h)*split_count(m,h,-1)
    return (total+signed)//2,(total-signed)//2


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("moving",type=int)
    p.add_argument("fixed",type=int)
    args = p.parse_args()
    m,h = args.moving,args.fixed
    even,odd = overlap_counts(m,h)
    print(f"{even} even and {odd} odd named sphere connectors")
    if h>=3 or m>=5:
        full = even+odd if m%2==0 or h%2==0 else odd
        print(f"{full} full symmetric simultaneous classes")
