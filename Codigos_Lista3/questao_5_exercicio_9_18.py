
def crossprod(u, v):
    if len(u) != 3 or len(v) != 3:
        raise ValueError("Os vetores devem ter exatamente 3 elementos.")

    # Calculando o produto vetorial
    x = u[1]*v[2] - u[2]*v[1]
    y = u[2]*v[0] - u[0]*v[2]
    z = u[0]*v[1] - u[1]*v[0]

    return [x, y, z]


u = [1, 2, 3]
v = [4, 5, 6]

uv = crossprod(u, v)
vu = crossprod(v, u)

produto1 = sum(uv[i] * u[i] for i in range(3))
produto2 = sum(vu[i] * v[i] for i in range(3))

print("u x v =", uv)
print("v x u =", vu)
print("<u x v, u> =", produto1)
print("<v x u, v> =", produto2)