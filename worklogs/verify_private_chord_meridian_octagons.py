"""Confirm the five private octagons in the shifted-cap chord chart."""

from collections import defaultdict
from itertools import permutations, product
from random import Random

from cut_registered_corner_ribbon import cut_normal_ribbon, disk_cycles
from verify_adaptive_ribbon_cap_voltages import verify_flat
from verify_primitive_ribbon_fillings import freely_reduce, inverse_word
from verify_shifted_face_caps_for_a_chord_involution import private_chords, shifted_face_caps
from verify_two_matching_batches_on_paired_prisms import cap_batch
from verify_zero_path_pivots_in_the_mirror_bouquet import mirror_bouquet


def sector_chart(order):
    g = len(order)
    p, orientation = private_chords(order)
    blocks, upper, lower, faces = shifted_face_caps(p)
    rim, bands, original = mirror_bouquet(blocks)
    long_face, = [face for face in faces if len(face) > 1]
    word = tuple(orientation[i] for i in long_face)
    dummy = 2*g+1
    assert word[0] == dummy
    dummy_image = inverse_word(word[1:])

    def project(original):
        if not original:
            return ()
        x, = original
        image = orientation[(abs(x)-1)//2]*(1 if x>0 else -1)
        if image == dummy:
            return dummy_image
        if image == -dummy:
            return inverse_word(dummy_image)
        return (image,)

    words = tuple(project(v) for v in original)
    f, q, w, history = cap_batch(rim, bands, words, upper+lower)
    verify_flat(f, q, w)
    sorted_blocks = sorted(range(len(blocks)), key=blocks.__getitem__)
    positions = [(i,'+') for i in sorted_blocks] + [(i,'-') for i in range(len(blocks))]
    names = [(side, i, sign, role) for side in 'UL' for i,sign in positions for role in 'er']
    return p, f, q, w, history, names


def verify(order):
    g = len(order)
    p, rotation, mate, words, history, names = sector_chart(order)
    faces = list(disk_cycles(rotation))
    owner = {x:i for i,face in enumerate(faces) for x in face}
    copies = defaultdict(list)
    for x, old in enumerate(history):
        if isinstance(old, int):
            copies[names[old]].append(x)
    used = set()
    curves = []
    for i in range(g):
        a = 3*i+1
        j = 2*a+1
        v = 2*p[a+1]
        u = v+1
        route = [('L',j,'+','e'), ('L',u,'+','r'), ('U',j,'-','r'),
                 ('L',v,'+','r'), ('U',j+1,'-','r')]
        curve, = [darts for darts in product(*(copies[label] for label in route))
                  if all(owner[mate[x]] == owner[y] for x,y in zip(darts,darts[1:]+darts[:1]))]
        assert freely_reduce((z for x in curve for z in words[x]), int.__neg__) == (g+i+1,)
        curves.append(curve)
        expected = [
            ((u,'+','e'),None,(j,'-','e'),(j-1,'-','r'),(j-1,'-','e'),None,(j+3,'+','e'),(u,'+','r')),
            ((u,'+','e'),(u,'+','r'),(j+3,'+','e'),None,(j,'-','e'),(j,'-','r'),(j+1,'-','e'),None),
            ((v,'+','e'),None,(j+1,'-','e'),(j,'-','r'),(j,'-','e'),None,(u,'+','e'),(v,'+','r')),
            ((v,'+','e'),(v,'+','r'),(u,'+','e'),None,(j+1,'-','e'),(j+1,'-','r'),(j+2,'-','e'),None),
            ((j,'+','e'),None,(j+2,'-','e'),(j+1,'-','r'),(j+1,'-','e'),None,(v,'+','e'),(j,'+','r')),
        ]
        for target, specification in zip(curve[1:]+curve[:1], expected):
            disk = owner[target]
            assert disk not in used
            used.add(disk)
            labels = tuple(names[history[x]][1:] if isinstance(history[x], int) else None
                           for x in faces[disk])
            assert len(labels) == len(specification)
            assert any(labels[k:]+labels[:k] == specification for k in range(len(labels)))
    signs = tuple(1 if x < y else -1 for x,y in enumerate(mate))
    cut_normal_ribbon(rotation, mate, signs, curves)
    return rotation, mate, words, history, names, curves


if __name__ == '__main__':
    for g in range(1, 5):
        for order in permutations(range(g)):
            verify(order)
    for seed in range(3):
        verify(Random(seed).sample(range(7), 7))
    print('Verified orientations, all five octagons, simultaneous turns, and primitive words.')
