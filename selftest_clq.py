# Self test of clq against brute force on random graphs (graph and complement mode, 1 to 3 threads).
import random, subprocess
random.seed(12345)
def brute_omega(n,adj):
    best=0
    def rec(cands,size):
        nonlocal best
        best=max(best,size)
        for idx,v in enumerate(cands):
            rec([w for w in cands[idx+1:] if adj[v][w]],size+1)
    rec(list(range(n)),0); return best
bad=0; tot=0
for trial in range(300):
    big = (trial%10==0)
    n=random.randint(80,130) if big else random.randint(5,70)
    p=0.5 if big else random.choice([0.3,0.5,0.6,0.7,0.85])
    adj=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i): adj[i][j]=adj[j][i]=int(random.random()<p)
    comp=trial%2
    eff=[[int(i!=j and adj[i][j]!=comp) for j in range(n)] for i in range(n)]
    open("st.adj","w").write(f"{n}\n"+"\n".join("".join(map(str,r)) for r in adj)+"\n")
    sub=sorted(random.sample(range(n),random.randint(max(1,n//2),n)))
    om=brute_omega(len(sub),[[eff[a][b] for b in sub] for a in sub])
    lines=[f"{need} {len(sub)} "+" ".join(map(str,sub)) for need in range(0,om+3)]
    open("st.tasks","w").write("\n".join(lines)+"\n")
    out=subprocess.run(["./clq","st.adj",str(comp),"st.tasks",str(1+trial%3)],capture_output=True,text=True).stdout.splitlines()
    assert out[-1].startswith("SUMMARY") and len(out)==om+4, out
    for need in range(0,om+3):
        tot+=1; t=out[need].split()
        exp="FOUND" if need<=om else "NONE"
        if t[6]!=exp: bad+=1; print("MISMATCH",trial,need,om,out[need])
        if t[6]=="FOUND" and need>0:
            w=list(map(int,out[need].split(":")[1].split()))
            assert len(set(w))==need and set(w)<=set(sub) and all(eff[a][b] for a in w for b in w if a!=b)
print("selftest decisions",tot,"mismatches",bad)
