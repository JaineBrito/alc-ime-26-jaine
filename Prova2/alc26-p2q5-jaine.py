
import numpy as np

def imagem_espelhada(v, u, w):
    v = np.asarray(v, dtype=float)
    u = np.asarray(u, dtype=float)
    w = np.asarray(w, dtype=float)

    if v.ndim != 2 or u.ndim != 2 or w.ndim != 2:
        raise ValueError("Os argumentos devem ser vetores coluna.")

    if v.shape[1] != 1 or u.shape[1] != 1 or w.shape[1] != 1:
        raise ValueError("Os argumentos devem ser vetores coluna.")

    if v.shape != u.shape or v.shape != w.shape:
        raise ValueError("Os três vetores devem ter a mesma dimensão.")

    B = np.hstack((u, w))

    if np.linalg.matrix_rank(B) < 2:
        raise ValueError("Os vetores u e w devem ser linearmente independentes.")

    coeficientes, _, _, _ = np.linalg.lstsq(B, v, rcond=None)
    projecao = B @ coeficientes

    v_espelhado = 2 * projecao - v

    return v_espelhado