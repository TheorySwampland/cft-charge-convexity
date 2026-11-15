# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2", "sympy>=1.13"]
# ///
"""General bilinear-channel and charged-critical leading-1/N beta functions.

All beta quantities returned here are multiplied by pi**2*N.
Uses the complete normalized real symmetric bilinear basis in quartic_running.py.
"""

import numpy as np
import sympy as sp

import quartic_running as qr


T = qr.normalized_basis()
STRUCTURE = np.einsum("aij,bjk,cki->abc", T, T, T, optimize=True) / 2
IDENTITY = np.eye(20)


def jordan_pair(left, right):
    """R(X,Y)_IJ = Tr(d_I X d_J Y), d_IKL=Tr(T_I T_K T_L)/2."""
    return np.einsum("iab,jba->ij", STRUCTURE @ left, STRUCTURE @ right, optimize=False)


def chain(matrix):
    matrix = np.asarray(matrix, dtype=float)
    squared = matrix @ matrix
    inverse = np.linalg.inv(squared + 16 * IDENTITY)
    return 32 * matrix @ inverse, 8 * squared @ inverse


def resummed_beta(matrix):
    """Full finite-quartic matrix beta, returning pi^2*N*beta_G."""
    matrix = np.asarray(matrix, dtype=float)
    even, odd = chain(matrix)
    leg = jordan_pair(odd, IDENTITY)
    mixed = jordan_pair(even, odd)
    difference = jordan_pair(even, even) - jordan_pair(odd, odd)
    return leg @ matrix + matrix @ leg + mixed + (matrix @ difference + difference @ matrix) / 8 - matrix @ mixed @ matrix / 16


def weak_beta(matrix):
    squared = matrix @ matrix
    leg = jordan_pair(squared, IDENTITY)
    paired = jordan_pair(matrix, matrix)
    cubic = jordan_pair(matrix, squared)
    return (leg @ matrix + matrix @ leg + matrix @ paired + paired @ matrix + 2 * cubic) / 2


def critical_frame(ratio):
    """Charged channel c/d=ratio, d=1; real/imaginary unit vectors and tangents."""
    ratio = float(ratio)
    norm = np.sqrt(ratio**2 + 2)
    real = np.zeros(20)
    imaginary = np.zeros(20)
    tangent_real = np.zeros(20)
    tangent_imaginary = np.zeros(20)
    for offset, sign in ((0, 1), (10, -1)):
        for i, j, vector, tangent in (
            (4, 8, real, tangent_real),
            (5, 9, imaginary, tangent_imaginary),
        ):
            vector[offset + i] = sign * ratio / (np.sqrt(2) * norm)
            vector[offset + j] = sign / norm
            tangent[offset + i] = -sign / norm
            tangent[offset + j] = sign * ratio / (np.sqrt(2) * norm)
    projector = np.outer(real, real) + np.outer(imaginary, imaginary)
    derivative_angle = (
        np.outer(tangent_real, real) + np.outer(real, tangent_real)
        + np.outer(tangent_imaginary, imaginary) + np.outer(imaginary, tangent_imaginary)
    )
    derivative_ratio = -np.sqrt(2) * derivative_angle / (ratio**2 + 2)
    return projector, real, imaginary, tangent_real, tangent_imaginary, derivative_ratio


def critical_flow(matrix, projector):
    """Return Q-projected finite beta and beta_P for a supplied critical P.

    No symmetry is assumed here: a nonzero inverse_mass_beta diagnoses failure
    of the proposed critical boundary to be invariant.
    """
    projector = np.asarray(projector, dtype=float)
    complement = IDENTITY - projector
    matrix = complement @ np.asarray(matrix, dtype=float) @ complement
    even, odd = chain(matrix)
    critical_odd = odd + 8 * projector
    leg = jordan_pair(critical_odd, IDENTITY)
    mixed = jordan_pair(even, critical_odd)
    difference = jordan_pair(even, even) - jordan_pair(critical_odd, critical_odd)
    finite = complement @ (
        leg @ matrix + matrix @ leg + mixed
        + (matrix @ difference + difference @ matrix) / 8
        - matrix @ mixed @ matrix / 16
    ) @ complement
    rotation = complement @ (leg + difference / 8 - matrix @ mixed / 16) @ projector
    projector_beta = rotation + rotation.T
    inverse_mass_beta = projector @ mixed @ projector / 16
    return {
        "matrix": matrix,
        "projector": projector,
        "finite_beta": finite,
        "projector_beta": projector_beta,
        "rotation": rotation,
        "inverse_mass_beta": inverse_mass_beta,
        "inverse_mass_residual": float(np.linalg.norm(inverse_mass_beta)),
    }


def critical_beta_matrix(matrix, ratio):
    """Critical flow specialized to the c/d ratio and its symmetry checks."""
    projector, real, imaginary, tangent_real, tangent_imaginary, derivative = critical_frame(ratio)
    result = critical_flow(matrix, projector)
    real_angle = tangent_real @ result["rotation"] @ real
    imaginary_angle = tangent_imaginary @ result["rotation"] @ imaginary
    ratio_beta = -(ratio**2 + 2) * (real_angle + imaginary_angle) / (2 * np.sqrt(2))
    result.update({
        "ratio_beta": float(ratio_beta),
        "projector_tangent_residual": float(np.linalg.norm(result["projector_beta"] - derivative * ratio_beta)),
        "angle_pair_residual": float(abs(real_angle - imaginary_angle)),
    })
    return result


def critical_chart_matrix(coordinates, ratio):
    """Eight physical local coordinates (p,q,s,x,u,w,H,K); c/d=ratio."""
    p, q, s, x, u, w, h, k = np.asarray(coordinates, dtype=float)
    couplings = np.array([p, q, s, x, u, 0, w, 0, h, k])
    projector = critical_frame(ratio)[0]
    complement = IDENTITY - projector
    return complement @ qr.invariant_coupling_matrix(couplings) @ complement


def critical_chart_beta(parameters, diagnostics=False):
    """Nine-coordinate critical beta for (p,q,s,x,u,w,H,K,R=c/d).

    R must be nonzero; signs can be fixed by field rephasings, so searches
    normally use R>0. Includes the derivative of the quotient coordinate map.
    """
    parameters = np.asarray(parameters, dtype=float)
    ratio = float(parameters[8])
    if abs(ratio) < 1e-12:
        raise ValueError("This chart excludes c/d=0.")
    matrix = critical_chart_matrix(parameters[:8], ratio)
    result = critical_beta_matrix(matrix, ratio)
    raw_beta = qr.invariant_coordinates(result["finite_beta"])
    physical_beta = qr.critical_quotient_coordinates(raw_beta, ratio, 1)
    raw_matrix = qr.invariant_coordinates(matrix)
    physical_beta[6] += (raw_matrix[5] / ratio**2 - raw_matrix[7]) * result["ratio_beta"]
    physical_beta[7] += (-raw_matrix[5] / ratio**2 - raw_matrix[7]) * result["ratio_beta"]
    output = np.append(physical_beta, result["ratio_beta"])
    if diagnostics:
        represented = critical_chart_matrix(qr.critical_quotient_coordinates(raw_beta, ratio, 1), ratio)
        result["finite_invariant_residual"] = float(np.linalg.norm(represented - result["finite_beta"]))
        result["full_fixed_point_residual"] = float(np.sqrt(
            np.linalg.norm(result["finite_beta"]) ** 2
            + np.linalg.norm(result["projector_beta"]) ** 2
            + np.linalg.norm(result["inverse_mass_beta"]) ** 2
        ))
        result["chart_beta"] = output
        return result
    return output


def exact_critical_witness():
    """Exact traces behind the generated critical H,K and ratio beta example."""
    raw = qr.raw_basis()
    trace = np.einsum("aij,bjk,cki->abc", raw, raw, raw, optimize=True)
    scales = [sp.sqrt(int(np.trace(item @ item)) / sp.Integer(2)) for item in raw]
    cache = {}

    def vector(k, l):
        if (k, l) not in cache:
            cache[k, l] = [(i, sp.Integer(trace[i, k, l]) / (2 * scales[i] * scales[k] * scales[l])) for i in range(20) if trace[i, k, l]]
        return cache[k, l]

    def exact_pair(left, right):
        result = sp.zeros(20)
        first = [(i, j, left[i, j]) for i in range(20) for j in range(20) if left[i, j] != 0]
        second = [(i, j, right[i, j]) for i in range(20) for j in range(20) if right[i, j] != 0]
        for k, m, x in first:
            for l, n, y in second:
                for i, first_value in vector(k, l):
                    for j, second_value in vector(m, n):
                        result[i, j] += x * y * first_value * second_value
        return result.applyfunc(sp.simplify)

    real = sp.zeros(20, 1)
    imaginary = sp.zeros(20, 1)
    tangent = sp.zeros(20, 1)
    for offset, sign in ((0, 1), (10, -1)):
        real[offset + 4], real[offset + 8] = sign / sp.sqrt(3), sign / sp.sqrt(6)
        imaginary[offset + 5], imaginary[offset + 9] = sign / sp.sqrt(3), sign / sp.sqrt(6)
        tangent[offset + 4], tangent[offset + 8] = -sign / sp.sqrt(6), sign / sp.sqrt(3)
    projector = real * real.T + imaginary * imaginary.T
    complement = sp.eye(20) - projector
    source = sp.Matrix(qr.invariant_coupling_matrix([-2, 1, 1, -3, 0, 0, 0, 0, 0, 0])).applyfunc(lambda value: sp.Rational(str(value)))
    finite = complement * exact_pair(source, projector) * complement
    h_coefficient = sp.simplify(sp.sqrt(2) * finite[4, 8] - finite[4, 4] / 2 - finite[8, 8])
    k_coefficient = sp.simplify(sp.sqrt(2) * finite[4, 18] + finite[4, 4] / 2 - finite[8, 8])
    ratio_kernel = exact_pair(source * source, sp.eye(20)) - 2 * exact_pair(source * source, projector)
    ratio_coefficient = sp.simplify(-6 / sp.sqrt(2) * (tangent.T * ratio_kernel * real)[0])
    return h_coefficient, k_coefficient, ratio_coefficient


def source_free_linearization():
    """Eight local-quartic directions at G0=0,c/d=2, in hat-beta units."""
    projector = critical_frame(2)[0]
    complement = IDENTITY - projector
    kernel = jordan_pair(projector, IDENTITY) - jordan_pair(projector, projector)
    columns = []
    for coordinate in np.eye(8):
        matrix = critical_chart_matrix(coordinate, 2)
        linear = 8 * complement @ (kernel @ matrix + matrix @ kernel + 2 * jordan_pair(matrix, projector)) @ complement
        columns.append(qr.critical_quotient_coordinates(qr.invariant_coordinates(linear), 2, 1))
    return np.asarray(columns).T


def main():
    point = np.array([-2, 1, 1, -3, 1, -1, 2, 1, -1, 1], dtype=int)
    matrix = qr.invariant_coupling_matrix(point)
    tensor = np.asarray(qr.leading_beta_exact(point), dtype=float).ravel()
    lifted = qr.invariant_coordinates(weak_beta(matrix))
    print("Noncommuting weak tensor residual:", np.max(np.abs(tensor - lifted)))
    for ratio in (1, 2, 3):
        result = critical_beta_matrix(np.zeros((20, 20)), ratio)
        known = -2 * ratio * (ratio**2 - 4) / (ratio**2 + 2)
        print("Charged critical ratio", ratio, "beta", result["ratio_beta"], "closed-form residual", result["ratio_beta"] - known)
    tau = (np.sqrt(10) + np.sqrt(34)) / (6 * np.pi)
    sample = np.array([-1 / (3 * tau), 1 / tau, 2 / (3 * tau), -4 / (3 * tau), 0, 0, 0, 0, 2])
    result = critical_chart_beta(sample, diagnostics=True)
    print("Critical source sample chart beta:", result["chart_beta"])
    for key in ("inverse_mass_residual", "projector_tangent_residual", "finite_invariant_residual", "full_fixed_point_residual"):
        print(key, result[key])
    print("Exact critical witness coefficients H,K,R:", exact_critical_witness())
    print("Source-free local-quartic eigenvalue:", np.sort(np.linalg.eigvals(source_free_linearization()).real))


if __name__ == "__main__":
    main()
