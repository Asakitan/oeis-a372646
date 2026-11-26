from itertools import product

def encode(signs):
    s=[0]
    for e in signs:
        s.append(s[-1]+e)
    return tuple(t-min(s)+1 for t in s)

def direct(k):
    result=set()
    def extend(p):
        if len(p)==k:
            if min(p)==1:
                result.add(tuple(p))
            return
        for v in (p[-1]-1,p[-1]+1):
            if 1<=v<=k:
                extend(p+[v])
    for h in range(1,k+1):
        extend([h])
    return result

for k in range(1,13):
    a={encode(s) for s in product((-1,1),repeat=k-1)}
    assert a==direct(k) and len(a)==2**(k-1)
print("Forward images = independently enumerated columns, k=1..12.")
