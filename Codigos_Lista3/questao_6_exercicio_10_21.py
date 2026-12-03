
import numpy as np
import matplotlib.pyplot as plt


wilkinson = lambda n: (
    np.diag(np.arange(n, 0, -1))
    + np.diag(np.full(n - 1, n), 1)
)

ordens = range(1, 16)
condicoes = []

for n in ordens:
    A = wilkinson(n)
    condicoes.append(np.linalg.cond(A))


plt.figure(figsize=(9, 5))
plt.plot(ordens, condicoes, marker='o')
plt.xlabel("Ordem da matriz")
plt.ylabel("Numero de condicao")
plt.title("Numero de condicao das matrizes de Wilkinson")
plt.yscale('log')
plt.grid(True)
plt.xticks(list(ordens))
plt.show()


print("b) Numeros de condicao:")

for n, condicao in zip(ordens, condicoes):
    print(f"Ordem {n}: {condicao:.6f}")


A = wilkinson(20).astype(float)

print("\nc) Autovalores da matriz original:")
print(np.linalg.eigvals(A))


A_perturbada = A.copy()
A_perturbada[19, 0] += 1e-10

print("\nAutovalores da matriz perturbada:")
autovalores = np.linalg.eigvals(A_perturbada)

for valor in sorted(autovalores, key=lambda x: -x.real):
    print(valor)