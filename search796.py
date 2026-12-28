import sys,time
# requires: pip install ortools
from ortools.sat.python import cp_model
def decide(n,target,timelimit=300,workers=4):
    by={}
    for a in range(1,n+1):
        for b in range(a+1,n+1): by.setdefault(a*b,[]).append((a,b))
    model=cp_model.CpModel()
    x=[None]+[model.NewBoolVar(f"x{i}") for i in range(1,n+1)]
    ncons=0
    for m,ps in by.items():
        if len(ps)>=3:
            ys=[]
            for a,b in ps:
                y=model.NewBoolVar(f"y{a}_{b}")
                model.AddMultiplicationEquality(y,[x[a],x[b]])
                ys.append(y)
            model.Add(sum(ys)<=2); ncons+=1
    model.Add(sum(x[1:])>=target)
    def isprime(p): return p>1 and all(p%d for d in range(2,int(p**.5)+1))
    for p in range(n//2+1,n+1):
        if isprime(p): model.Add(x[p]==1)
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=float(timelimit)
    solver.parameters.num_search_workers=workers
    t0=time.time(); st=solver.Solve(model); dt=time.time()-t0
    name=solver.StatusName(st)
    A=[i for i in range(1,n+1) if st in (cp_model.OPTIMAL,cp_model.FEASIBLE) and solver.Value(x[i])]
    print(f"n={n} target>={target}: {name} |A|={len(A)} prodcons={ncons} time={dt:.1f}s",flush=True)
    if A: print("A=",A,flush=True)
    return name,A
if __name__=='__main__':
    decide(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 300,
           int(sys.argv[4]) if len(sys.argv)>4 else 4)
