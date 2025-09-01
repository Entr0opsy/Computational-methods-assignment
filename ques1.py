import math

def bisection(f, a, b, tol=1e-6, maxit=100):
    fa, fb = f(a), f(b)
    if fa*fb >= 0:
        raise ValueError("f(a) and f(b) must have opposite signs.")
    it = 0
    while (b - a) / 2.0 > tol and it < maxit:
        c = (a + b) / 2.0
        fc = f(c)
        if fa * fc <= 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
            it += 1
    return (a + b) / 2.0, it


f1 = lambda x: x**3 + 4*x**2 - 10
root, it = bisection(f1, 1.0, 2.0, tol=1e-4)
print(root, it)

#ans root=1.36517333984375 it=9