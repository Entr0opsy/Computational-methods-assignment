def newton(h, hp, x0, tol=1e-12, maxit=50):
    xs = [x0]
    for _ in range(maxit):
        x1 = x0 - h(x0)/hp(x0)
        xs.append(x1)
        if abs(x1 - x0) < tol:
            break
        x0 = x1
    return xs

import math
h = lambda x: 3*x*math.log(x) - 7
hp = lambda x: 3*math.log(x) + 3
xs = newton(h, hp, 2.0)
for i, x in enumerate(xs[:6]):
    print(i, x, h(x))

