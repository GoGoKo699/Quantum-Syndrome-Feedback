from itertools import product
from math import isclose
# A two-valued test of the innovation recursion
u=.1
mu=.01
for L in [0,1,4,8]:
    for a in product([u,-u],repeat=6):
        y=0
        signs=[]
        for t in range(6):
            signs.append(1 if y<=0 else -1)
            y+=mu*signs[-1]
            j=t-L
            if j>=0:
                y+=signs[j]*(a[j]-mu)
            direct=sum(s*(a[k] if k<=j else mu) for k,s in enumerate(signs))
            assert isclose(y,direct,abs_tol=1e-12)
print('Prediction agrees with every delayed prefix')
