"""Finite optional archive-collapse probe; no general legality claim."""
from verify_cloned_shadow_tree_pooling import State,run_bin

if __name__=='__main__':
    s=State(5)
    tree=[('T0','T1'),('T1','T2'),('T2','T3')]
    run_bin(s,tree,[0,2],0,collapse_archives=True)
    run_bin(s,tree,[1,3],1,collapse_archives=True)
