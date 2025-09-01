import math
f = lambda x: math.exp(-x)*math.cos(x) - 0.1
fp = lambda x: math.exp(-x)*(-math.cos(x) - math.sin(x))
xs = [1.0]
while True:
    x1 = xs[-1] - f(xs[-1])/fp(xs[-1])
    xs.append(x1)
    if abs(xs[-1]-xs[-2]) < 1e-6:
        break
print(f"no of iterations: {len(xs)-1} and root obtained is: {xs[-1]}")