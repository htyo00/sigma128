from math import gcd, prod
from os import listdir

P = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def prime(n):
    for p in P:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in P:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def rho(n):
    if n % 2 == 0:
        return 2
    for c in range(1, 100):
        y, r, g = 2, 1, 1
        while g == 1:
            x, q, k = y, 1, 0
            for _ in range(r):
                y = (y * y + c) % n
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g

def fac(n, d):
    if n == 1:
        return
    if prime(n):
        d[n] = d.get(n, 0) + 1
        return
    p = rho(n)
    fac(p, d)
    fac(n // p, d)

def sigma(n):
    d = {}
    fac(n, d)
    return prod((p ** (e + 1) - 1) // (p - 1) for p, e in d.items())


name = listdir('/input')[0]
_, *xs = map(int, open('/input/' + name, 'rb').read().split())
open('/output/' + name[:-2] + 'out', 'w').write(
    '\n'.join(str(sigma(x)) for x in xs) + '\n')
