import math

def secant(f, t0, t1, k=2):
    its = [(0, t0, f(t0)), (1, t1, f(t1))]
    for i in range(2, k+2): # produce t2 then t3 for "two iterations"
        f0, f1 = f(t0), f(t1)
        t2 = t1 - f1 * (t1 - t0) / (f1 - f0)
        its.append((i, t2, f(t2)))
        t0, t1 = t1, t2
    return its


g = lambda t: 5*math.exp(-t) - 1
its = secant(g, 2.0, 3.5, k=2)
for k, t, gt in its:
    print(k, t, gt)

