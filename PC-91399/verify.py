import json

S = 1 << 15
SS = S * S
BOUND = 2819 * SS
CAP = 1200000


def upper_root(n):
    if not n:
        return 0
    a = 1 << ((n.bit_length() + 1) // 2)
    while True:
        b = (a + n // a) // 2
        if b >= a:
            return a + int(a * a < n)
        a = b


def check():
    counts = [0, 0, 0, 0]
    margin = 10000 * SS
    stack = [(0, S, 0, S, 0, S, 0, S)]
    total = 0
    depth = 0
    status = 'PASS'
    witness = None
    while stack:
        if total >= CAP:
            status = 'LIMIT'
            break
        total += 1
        depth = max(depth, len(stack))
        x, X, y, Y, u, U, v, V = stack.pop()
        if u > X or v > Y:
            counts[3] += 1
            continue
        x, y, U, V = max(x, u), max(y, v), min(U, X), min(V, Y)
        box = (x, X, y, Y, u, U, v, V)
        g = max(0, u * (2 * S - u) - X * X)
        g += max(0, v * (2 * S - v) - Y * Y)
        z = U * U + V * V
        t = (U + V) * S - U * V
        m = max(-240 * x * S - 560 * y * S + 480 * x * y,
                -240 * X * S - 560 * y * S + 480 * X * y,
                -240 * x * S - 560 * Y * S + 480 * x * Y,
                -240 * X * S - 560 * Y * S + 480 * X * Y)
        d = 439 * SS + m + 80 * z - 96 * g
        if 10 * d <= BOUND:
            counts[0] += 1
            margin = min(margin, BOUND - 10 * d)
            continue
        b = (309 * SS - 40 * x * S - 360 * y * S
             - 120 * (x * x + y * y) + 400 * X * Y
             + 80 * (z + t) - 176 * g)
        if 10 * b <= BOUND:
            counts[1] += 1
            margin = min(margin, BOUND - 10 * b)
            continue
        a1 = (S - v) * (X - u)
        a2 = S * (Y - v)
        h = (276 * SS - 260 * x * S - 580 * y * S
             + 12 * (X * X + Y * Y) + 488 * X * Y
             + 80 * z + 168 * t - 88 * g
             + 176 * (a1 + a2 + 2 * upper_root(a1 * a2)))
        if 10 * h <= BOUND:
            counts[2] += 1
            margin = min(margin, BOUND - 10 * h)
            continue
        widths = [X - x, Y - y, U - u, V - v]
        if max(widths) <= 1:
            status = 'UNRESOLVED'
            witness = [list(box), d, b, h]
            break
        k = 2 * widths.index(max(widths))
        mid = (box[k] + box[k + 1]) // 2
        stack.append(box[:k] + (mid,) + box[k + 1:])
        stack.append(box[:k + 1] + (mid,) + box[k + 2:])
    if status == 'PASS' and 2 * sum(counts) != total + 1:
        status = 'COVER_ERROR'
    print(json.dumps({'status': status, 'scale': S, 'bound_hundredths': 2819,
                      'boxes': total, 'certified_D_B_H_empty': counts,
                      'min_margin_over_100_scale_squared': margin,
                      'max_stack': depth, 'remaining': len(stack),
                      'witness': witness}, separators=(',', ':')))


if __name__ == '__main__':
    check()
