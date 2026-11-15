"""Finite-N beta-deformed SU(N) clock/shift mass matrices.

Run: uv run --with numpy python research/cft-weak-charge-superadditivity/work/beta-moduli-spectrum.py
"""

import numpy as np


def basis(n, include_identity=False):
    result = []
    for i in range(n):
        for j in range(i + 1, n):
            s = np.zeros((n, n), dtype=complex)
            s[i, j] = s[j, i] = 1 / np.sqrt(2)
            result.append(s)
            s = np.zeros((n, n), dtype=complex)
            s[i, j], s[j, i] = -1j / np.sqrt(2), 1j / np.sqrt(2)
            result.append(s)
    for k in range(1, n):
        s = np.zeros((n, n), dtype=complex)
        s[np.arange(k), np.arange(k)] = 1 / np.sqrt(k * (k + 1))
        s[k, k] = -k / np.sqrt(k * (k + 1))
        result.append(s)
    if include_identity:
        result.append(np.eye(n) / np.sqrt(n))
    return np.array(result)


def mass_system(n, a=1.0, b=1.0, c=0.0, h=1.0, g=1.0, unitary=False):
    t = basis(n, unitary)
    d = len(t)
    omega = np.exp(2j * np.pi / n)
    q = np.exp(-1j * np.pi / n)
    u = np.diag(omega ** np.arange(n))
    v = np.roll(np.eye(n), 1, axis=0)
    x, y, z = a * u, b * v, c * np.linalg.inv(u @ v)
    m = np.zeros((3 * d, 3 * d), dtype=complex)
    for i, ti in enumerate(t):
        for j, tj in enumerate(t):
            m[i, d + j] = h * np.trace(q * ti @ tj @ z - q.conjugate() * ti @ z @ tj)
            m[d + i, 2 * d + j] = h * np.trace(q * x @ ti @ tj - q.conjugate() * x @ tj @ ti)
            m[i, 2 * d + j] = h * np.trace(q * ti @ y @ tj - q.conjugate() * ti @ tj @ y)
    m = m + m.T
    gauge_map = np.concatenate([np.array([ti @ f - f @ ti for ti in t]).reshape(d, -1).T for f in (x, y, z)], axis=0)
    vector_m2 = g**2 * gauge_map.conj().T @ gauge_map
    return m, vector_m2


def eigen_group(e, tol=1e-8):
    e = np.sort(e)
    result = []
    for v in e:
        if result and abs(v - result[-1][0]) < tol:
            result[-1][1] += 1
        else:
            result.append([float(v), 1])
    return result


def analytic_spectrum(n, a, b, c, h=1.0, g=1.0):
    """Return complete SU(n) vector/chiral squared-mass multisets, n >= 3."""
    aa, bb, cc = abs(a)**2, abs(b)**2, abs(c)**2
    lattice = [4 * (aa * np.sin(np.pi * p / n)**2
                    + bb * np.sin(np.pi * q / n)**2
                    + cc * np.sin(np.pi * (p + q) / n)**2)
               for p in range(n) for q in range(n) if (p, q) != (0, 0)]
    s = 4 * np.sin(np.pi / n)**2
    chiral = list(np.repeat(lattice, 2))
    for removed in s * np.array([aa + bb, bb + cc, cc + aa]):
        for _ in range(2):
            idx = int(np.argmin(np.abs(np.asarray(chiral) - removed)))
            if abs(chiral[idx] - removed) > 1e-8:
                raise ValueError("Special eigenvalue missing")
            chiral.pop(idx)
    chiral += [0.0] * (n * n + 5)
    return h**2 * np.array(chiral), g**2 * np.array(lattice)


def kahler_loop(n, a, b, c=0.0, unitary=False, conformal=True):
    # This conformality relation is the one-loop fixed finite-N relation.
    f = 1 - 4 * np.sin(np.pi / n)**2 / n**2
    h = 1 / np.sqrt(f) if conformal and not unitary else 1
    m, v = mass_system(n, a, b, c, h=h, unitary=unitary)
    chiral = np.linalg.eigvalsh(m.conj().T @ m)
    vector = np.linalg.eigvalsh(v)
    def trace_xlog(x):
        x = x[x > 1e-9]
        return np.sum(x * (np.log(x) - 1))
    # 32 pi^2 K_1 = -Tr chiral f(M^dag M) + 2 Tr vector f(M_V^2).
    return -trace_xlog(chiral) + 2 * trace_xlog(vector)


if __name__ == "__main__":
    for n in (3, 4, 5):
        for unitary in (False, True):
            for c in (0.0, 0.4):
                m, v = mass_system(n, c=c, unitary=unitary)
                print({"n": n, "group": "U" if unitary else "SU", "c": c,
                       "chiral_m2": eigen_group(np.linalg.eigvalsh(m.conj().T @ m)),
                       "vector_m2": eigen_group(np.linalg.eigvalsh(v))})
        for t in (0.0, 0.1, 0.3, 0.6):
            print({"n": n, "shape": t, "32pi2_K1": kahler_loop(n, np.sqrt(1 + t), np.sqrt(1 - t))})
