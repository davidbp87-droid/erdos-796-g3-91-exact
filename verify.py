import json, itertools, sys
from collections import Counter
R=json.load(open('results.json'))
def check(A,n):
    assert len(A)==len(set(A)) and all(1<=a<=n for a in A), "range/distinct"
    c=Counter(a*b for a,b in itertools.combinations(sorted(A),2))
    bad={m:v for m,v in c.items() if v>2}
    assert not bad, f"products with >2 representations: {bad}"
    return max(c.values()) if c else 0
w=R['witness_91']; assert len(w)==67
print("witness_91 size",len(w),"max representations",check(w,91))
w2=R['witness_92']; assert len(w2)==67
print("witness_92 size",len(w2),"max representations",check(w2,92))
# negative controls: mutated witnesses must be rejected or shrink
def rejected(A,n):
    try: check(A,n); return False
    except AssertionError: return True
controls=0
# add each missing element of [91] to witness_91: at least the additions that create a triple must reject;
# count rejections (not all need reject: a valid 68-set would refute the claim, so assert ALL reject)
missing=[i for i in range(1,92) if i not in w]
for i in missing:
    assert rejected(w+[i],91), f"adding {i} gives valid 68-set: claim false"
    controls+=1
print(f"negative controls: all {controls} single additions to witness_91 rejected")
assert rejected(list(range(1,30)),91); controls+=1
assert rejected(w+[91],91); controls+=1  # duplicate
assert rejected(w[:-1]+[92],91); controls+=1  # out of range
print(f"negative controls total {controls} PASS")
print("ALL CHECKS PASS")
