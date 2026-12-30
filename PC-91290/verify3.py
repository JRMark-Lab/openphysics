import json

S = 3 * 2**25
LIMIT = 700000
TANGENTS = ((0, 1), (1, 3), (1, 2), (1, 4), (1, 6), (1, 1))


def ceil_div(n, d):
    return -((-n) // d)


def root(n):
    if not n:
        return 0
    x = 1 << ((n.bit_length()+1)//2)
    while True:
        y = (x+n//x)//2
        if y >= x:
            return x
        x = y


def numerator(r, h):
    return 2 * (h**3 - r*h*h + r*r*(S-h))


def minimum(a, b, alpha, beta, w):
    if b >= 0:
        return a
    if beta and w*beta*beta > S*(alpha*beta-b):
        return a*beta*beta+2*alpha*beta*b-b*b
    return S*S*a+2*b*w*S+max(0, beta*w-alpha*S)**2


def bound(box):
    l, r, m0, h, p, k = box
    l = max(l, m0)
    if l > r:
        return 0, l-r
    h = min(h, r)
    rl, ru = l*l//S, ceil_div(r*r, S)
    k = min(k, ru)
    if p > k:
        return 0, p-k
    a, A = max(0, rl-k), ru-p
    b, B = (S-k)*a//k, ceil_div((S-p)*A, p)
    y, Y = 9*(S-h)**2//S, ceil_div(9*(S-m0)**2, S)
    d = B*(Y-S)-(S-r)**2
    if d < 0:
        return 1, -d
    prod = 3*h*(S-m0)*(3*S-2*m0)**2-4*l**3*S
    if prod < 0:
        return 2, -prod
    q = max(max(0, l-k)**2//k, b+(S-r)**2//S)
    w = ceil_div(prod, 4*l**3)
    if q:
        w = min(w, ceil_div(d, q))
    z = numerator(max(l, h), h)//(h*S)
    Z = ceil_div(numerator(r, m0), m0*S)
    E = ceil_div(2*l*(S-l), S)
    x = max(0, z-E)
    P = q+2*l
    for iteration in range(3):
        tt = 1+root(S*(S+w))
        m = min(P, 2*l*l*S//(h*tt),
                2*rl+2*l*(l*S-h*h)//(h*(S+tt)))
        if not q or m <= k+ru:
            break
        num = (2*r-p-r*r//S)*d-x*q*S
        if num < 0:
            return 3, -num
        new_w = ceil_div(num, q*(m-k-ru))
        if new_w >= w:
            break
        w = new_w
    t = max(0, z-S+rl+b*(y-S)//S)
    T = max(0, Z-S+ru+ceil_div(B*(Y-S), S))
    c = z+b*y//S
    C = Z+ceil_div(B*Y, S)
    K = S-rl+B
    W = S-rl-z+ceil_div((S-p)*(Y-S), S)
    H = max(0, z*z-E*E)
    r0 = max(l, min(r, 2*S//3))
    J = m*z-ceil_div(4*r0*r0*(S-r0), S)
    beta = max(0, m-2*k)
    for index, (n, den) in enumerate(TANGENTS):
        f = den+n
        positive = f*f*z-n*f*K+2*den*f*a-den*den*ru > 0
        if not positive and (n or C > 2*p):
            continue
        bt = n*t//den
        alpha = ceil_div(n*T, den)
        base = H-alpha*alpha
        if base <= 0:
            continue
        rad = 4*A*max(0, W-bt)
        low = c+bt
        disc = low*low-rad
        if not positive and disc <= 0:
            continue
        G = ceil_div(rad, low+root(max(0, disc)))
        if G > z or base <= 2*G*T:
            continue
        boost = (z-G)*den+n*x
        if boost*S < max(0, den*ru-n*q)*w:
            continue
        diff = 2*r*(S-r)//S-ceil_div(B*Y, S)
        offset = 2*a*(max(0, P-2*k)+f*t//den)
        offset += 4*(ru if diff < 0 else rl)*diff
        offset += 2*m*boost//den
        slope = J+min(0, n*m-2*k*f)*T//den
        slope += min(0, offset)*w//(16*S)
        m1 = minimum(base, slope, alpha, beta, w)
        if m1 <= 0:
            continue
        m2 = minimum(base-2*G*T, slope+G*(P-m), alpha, beta, w)
        if m2 <= 0:
            continue
        m3 = minimum(base+4*a*x, slope+2*A*min(0, m-2*r),
                     alpha, beta, w)
        if m3 > 0:
            return 4+index, min(m1, m2, m3)
    return -1, 0


def run():
    stack = [(S//2, S, S//64, 2*S//3, S//4, S)]
    counts = [0]*(4+len(TANGENTS))
    margins = [None]*len(counts)
    total = 0
    width = 1
    unresolved = None
    while stack and total < LIMIT:
        box = stack.pop()
        total += 1
        reason, gap = bound(box)
        if reason >= 0:
            counts[reason] += 1
            if margins[reason] is None or gap < margins[reason]:
                margins[reason] = gap
            continue
        lengths = [box[1]-box[0], box[3]-box[2], box[5]-box[4]]
        scores = [scale*w if w > 1 else 0
                  for w, scale in zip(lengths, (3, 3, 1))]
        if max(scores) == 0:
            unresolved = box
            break
        i = 2*scores.index(max(scores))
        j = (box[i]+box[i+1])//2
        stack.append(box[:i]+(j,)+box[i+1:])
        stack.append(box[:i+1]+(j,)+box[i+2:])
        width = max(width, len(stack))
    ok = not stack and unresolved is None and total+1 == 2*sum(counts)
    print(json.dumps(dict(status="PASS" if ok else "INCOMPLETE", scale=S,
                          limit=LIMIT, boxes=total, leaves=counts,
                          margins=margins, max_stack=width,
                          remaining=len(stack), unresolved=unresolved)))


if __name__ == "__main__":
    run()
