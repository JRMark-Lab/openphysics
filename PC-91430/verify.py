from fractions import Fraction as F
from math import factorial as fac
import json

N, L, depth, cap = 12, 17, 15, 1000
eps = F(1, 10**9)


def choose(n, k):
    if k < 0 or k > n:
        return 0
    return fac(n) // (fac(k) * fac(n - k))


def den(n):
    return F((-1)**n * 3 * 2**(2*n+3), fac(2*n+4))


def num(n, which):
    b = F((-1)**n * 6 * (2*n+2), fac(2*n+3))
    return F((-1)**n * 6, fac(2*n+1)) - b if which == 0 else b


def quotient(which):
    u = []
    for n in range(N+1):
        u.append(num(n, which) - sum(den(k)*u[n-k] for k in range(1, n+1)))
    residual = sum(abs(sum(den(k)*u[n-k] for k in range(n-N, N+1)))
                   for n in range(N+1, 2*N+1))
    size = sum(map(abs, u))
    err = F(5, 4) * (residual + F(24, fac(2*N+3)) + 2*abs(den(N+1))*size)
    return u, err + size/F(fac(L))


def moment(n, j):
    return F((-1)**abs(j) * choose(2*n, n+j), 4**n)


def coefficient(j, l, u):
    r = l // 2

    def weight(n):
        if l % 2:
            return (moment(n+r, j+1) - moment(n+r, j-1))/4
        return moment(n+r, j)

    return F((-1)**r, fac(l)) * sum(v*weight(n) for n, v in enumerate(u))


def bernstein(c):
    d = len(c) - 1
    p = [sum(c[j]*choose(j, k)*2**k*(-1)**(j-k) for j in range(k, d+1))
         for k in range(d+1)]
    return [sum(p[k]*F(choose(i, k), choose(d, k)) for k in range(i+1))
            for i in range(d+1)]


def split(c):
    left, right = [], []
    while c:
        left.append(c[0])
        right.append(c[-1])
        c = [(a+b)/2 for a, b in zip(c, c[1:])]
    return left, right[::-1]


def certify():
    (a, ea), (b, eb) = quotient(0), quotient(1)
    result = dict(status="UNRESOLVED", N=N, L=L, denominator=10**9, cells=[], nodes=0)
    if ea + eb >= eps:
        return result
    for j in [1, 2]:
        c = [coefficient(j, l, b if l % 2 else a) for l in range(L+1)]
        dc = [l*c[l] for l in range(1, L+1)]
        counts = [0, 0, 0, 0]
        covered, deepest, nodes = 0, 0, 0
        stack = [(bernstein(c), bernstein(dc), 0)]
        while stack:
            if result["nodes"] >= cap:
                return result
            v, w, h = stack.pop()
            result["nodes"] += 1
            nodes += 1
            deepest = max(deepest, h)
            for kind, bound in enumerate([min(v), -max(v), min(w), -max(w)]):
                if bound > eps:
                    counts[kind] += 1
                    covered += 2**(depth-h)
                    break
            else:
                if h == depth:
                    return result
                v0, v1 = split(v)
                w0, w1 = split(w)
                stack.extend([(v1, w1, h+1), (v0, w0, h+1)])
        if covered != 2**depth or nodes+1 != 2*sum(counts):
            return result
        result["cells"].append(dict(j=j, counts=counts, depth=deepest,
                                    covered=covered, nodes=nodes))
    result["status"] = "PASS"
    return result


if __name__ == "__main__":
    print(json.dumps(certify(), sort_keys=True, separators=(",", ":")))
