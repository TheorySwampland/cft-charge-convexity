# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Check the six-parameter SU(n) chart through the c=0 clock/shift slice."""

import numpy as np


def chart(n, parameters):
    a, b, c, zeta1, zeta2, zeta3 = parameters
    q = np.exp(2j * np.pi / n)
    p = np.diag(q ** np.arange(n))
    r = np.roll(np.eye(n, dtype=complex), 1, axis=0)
    pinv = p.conj().T
    rinv = r.conj().T
    x = a * p
    y = b * r + zeta3 / a * pinv
    z = (
        c * rinv @ pinv
        + zeta2 / a * pinv
        + zeta1 / b * rinv
        + q * zeta2 * zeta3 / (a**2 * b) * rinv @ pinv @ pinv
    )
    return q, (x, y, z)


def invariant(n, parameters):
    _, (x, y, z) = chart(n, parameters)
    return np.array(
        [
            np.trace(np.linalg.matrix_power(x, n)),
            np.trace(np.linalg.matrix_power(y, n)),
            np.trace(x @ y @ z),
            np.trace(y @ z),
            np.trace(z @ x),
            np.trace(x @ y),
        ]
    ) / n


for n in (3, 4):
    parameters = np.array(
        [1.2 + 0.3j, 0.8 - 0.2j, 0, 0.13 + 0.07j, -0.09 + 0.11j, 0.16 - 0.04j],
        dtype=complex,
    )
    q, matrices = chart(n, parameters)
    x, y, z = matrices
    targets = (parameters[5], parameters[3], parameters[4])
    residual = max(
        np.linalg.norm(left @ right - q * right @ left - (1 - q) * target * np.eye(n))
        for left, right, target in zip((x, y, z), (y, z, x), targets)
    )
    traceless_residual = max(abs(np.trace(matrix)) for matrix in matrices)
    print(f"n={n}: central F-term residual={residual:.3e}; trace residual={traceless_residual:.3e}")
    assert residual < 1e-12
    assert traceless_residual < 1e-12

    base = parameters.copy()
    base[2:] = 0
    step = 1e-5
    basis = np.eye(6, dtype=complex)
    jacobian = np.column_stack(
        [(invariant(n, base + step * v) - invariant(n, base - step * v)) / (2 * step) for v in basis]
    )
    singular = np.linalg.svd(jacobian, compute_uv=False)
    expected_det = n**2 * base[0] ** n * base[1] ** n
    relative_error = abs(np.linalg.det(jacobian) / expected_det - 1)
    print(f"n={n}: invariant tangent rank={np.linalg.matrix_rank(jacobian)}; min singular value={singular[-1]:.8f}; determinant relative error={relative_error:.3e}")
    assert np.linalg.matrix_rank(jacobian) == 6
    assert relative_error < 1e-8
