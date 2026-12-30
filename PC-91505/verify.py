import json
def isqrt(x):
    l, h = 0, x+1
    while h-l > 1:
        m = (l+h)//2
        if m*m <= x:
            l = m
        else:
            h = m
    return l

D = 10**30

class I:
    __slots__ = ("l", "h")
    def __init__(self, l, h=None):
        if h is None:
            self.l = self.h = l*D
        else:
            self.l, self.h = l, h
        assert type(self.l) is int and type(self.h) is int and self.l <= self.h

    @staticmethod
    def wrap(x):
        return x if isinstance(x, I) else I(x)

    def __neg__(self):
        return I(-self.h, -self.l)

    def __add__(self, b):
        b = I.wrap(b)
        return I(self.l+b.l, self.h+b.h)

    __radd__ = __add__

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self) + b

    def __mul__(self, b):
        b = I.wrap(b)
        p = (self.l*b.l, self.h*b.l, self.l*b.h, self.h*b.h)
        return I(min(p)//D, -((-max(p))//D))

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = I.wrap(b)
        if b.h < 0:
            return (-self)/(-b)
        assert b.l > 0
        return self*I(D*D//b.h, -((-D*D)//b.l))

    def zero(self):
        return self.l <= 0 <= self.h

def sign(a,b):
    return (-1)**(((a>>1)&b&1)+(((a>>3)&(b>>2))&1))

def trans(a):
    return sign(a,a)

def rp(k):
    return (1,0,-1,0)[k%4]

def ix(k):
    return (k&3, k>>2)

indices = range(16)
weight = [sum(int(c!=0) for c in ix(i)) for i in indices]
z = isqrt(21*D*D)
assert z*z < 21*D*D < (z+1)*(z+1)
root = I(z,z+1)
a, b = (3*root+1)/16, (root-1)/16
v = [a,b,b,-b]
s = [v[i]*v[j] for i,j in map(ix,indices)]
lam = [x*x for x in s]
assert (sum(lam)-1).zero()
y = (a-b)/(a+b)
assert 0 < y.l and y.h < D
u, total = y,I(0)
for j in range(60):
    total += u/(2*j+1)
    u = u*y*y
tail = u/(121*(1-y*y))
ell = 4*(total+I(0,tail.h))
assert 2*D < ell.l <= ell.h < 3*D
dd = {}
for i in indices:
    for j in indices:
        if weight[i] == weight[j]:
            dd[i,j] = I(1)/lam[i]
        else:
            dd[i,j] = ell*(weight[j]-weight[i])/(lam[i]-lam[j])
        assert dd[i,j].l > 0

def tangent(p,q):
    e = int(trans(p)*trans(q)<0)
    Y = {(k^p,k^q):s[k]*sign(k,p)*sign(k,q) for k in indices}
    d = {(i,j):Y[i,j]*s[j]+(-1)**(1+e)*Y[j,i]*s[i] for i,j in Y}
    return (p,q,e,Y,d)

def coeff(t1,t2):
    p,q,e,Y,dx = t1
    r,t,f,Z,dz = t2
    assert p^q == r^t
    h = rp(e-f)
    w = h*sum(weight[i]*Y[i,j]*Z[i,j] for i,j in Y)
    tr = h*sum(Y[k]*Z[k] for k in Y)
    m = -rp(e+f)*(sign(p,r)*sign(q,t)+sign(r,p)*sign(t,q))
    for k in indices:
        term = m*s[k]*s[k^p^r]*sign(k,p^r)*sign(k,q^t)/2
        w += weight[k^p^r]*term
        tr += term
    assert tr.zero(), ("norm",p,q,r,t)
    return ell*w-h*sum(dd[i,j]*dx[i,j]*dz[i,j] for i,j in Y)/2

def validate():
    def action(k,j):
        x,z = (k&1)|((k>>1)&2), ((k>>1)&1)|((k>>2)&2)
        return j^x,(-1)**((j&z&1)+((j&z)>>1))
    for a0 in indices:
        for b0 in indices:
            for j in range(4):
                l,h = action(b0,j)
                m,g = action(a0,l)
                n,f = action(a0^b0,j)
                assert (m,h*g)==(n,sign(a0,b0)*f)
    blocks = []
    gauge = 0
    for xor in indices:
        all_t = [tangent(p,p^xor) for p in indices]
        active = [x for x in all_t if x[0] and x[1]]
        for x in all_t:
            if not x[0] or not x[1]:
                for z0 in all_t:
                    assert coeff(x,z0).zero(), ("local unitary",x[:2],z0[:2])
                    gauge += 1
        mat = [[coeff(x,z0) for z0 in active] for x in active]
        n = len(mat)
        for i in range(n):
            for j in range(n):
                assert (mat[i][j]-mat[j][i]).zero()
        pivots = []
        for k in range(n):
            piv = mat[k][k]
            if piv.l<=0:
                raise ArithmeticError(("nonpositive or inconclusive",xor,k,piv.l,piv.h))
            pivots.append(piv.l)
            for i in range(k+1,n):
                for j in range(i,n):
                    mat[i][j] -= mat[k][i]*mat[k][j]/piv
        blocks.append([xor,n,min(pivots)])
    assert sum(x[1] for x in blocks)==225 and gauge==496
    print(json.dumps(dict(scale=D,ell=[ell.l,ell.h],blocks=blocks,
                          gauge_checks=gauge,status="all pivots positive")))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization")
    validate()
