# Second implementation: brute-force exact g3(n) for small n from the definition,
# compared with OEIS A401834 prefix; witness rechecked by direct triple search.
import itertools, json
# OEIS A401834 b-file (read 2026-12-28): n=1..12 -> 1,2,3,4,5,6,7,8,9,10,11,11; ends n=65 -> 50.
A401834_prefix={46:36,47:37,48:38,49:39,50:39,51:40,52:40,53:41,54:42,55:43,56:43,57:44,58:45,59:46,60:46,61:47,62:48,63:48,64:49,65:50}
def valid(A):
    seen={}
    for a,b in itertools.combinations(sorted(A),2):
        seen[a*b]=seen.get(a*b,0)+1
        if seen[a*b]>2: return False
    return True
def g3_brute(n):
    for size in range(n,0,-1):
        for A in itertools.combinations(range(1,n+1),size):
            if valid(A): return size
    return 0
vals=[g3_brute(n) for n in range(1,13)]
print("brute g3(1..12) =",vals)
assert vals==[1,2,3,4,5,6,7,8,9,10,11,11], vals  # OEIS A401834 b-file
R=json.load(open('results.json'))
assert valid(R['witness_91']) and len(R['witness_91'])==67
assert valid(R['witness_92']) and len(R['witness_92'])==67
# increment bound sanity on brute values
assert all(vals[i]<=vals[i-1]+1 for i in range(1,len(vals)))
print("verify2 PASS")
