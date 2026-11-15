# /// script
# requires-python = ">=3.11"
# ///
"""Formal cyclic-trace expansion of a gyroscopic scalar frequency sum.

Run with: uv run work/higher_dimension_log.py
Uses noncommuting words, so the identities do not assume [A, B] = 0.
"""

from fractions import Fraction as F
from itertools import product


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for word, coefficient in polynomial.items():
            result[word] = result.get(word, F(0)) + coefficient
    return {word: value for word, value in result.items() if value}


def scale(polynomial, scalar):
    return {word: scalar * value for word, value in polynomial.items() if scalar * value}


def multiply(left, right):
    result = {}
    for word_l, coefficient_l in left.items():
        for word_r, coefficient_r in right.items():
            word = word_l + word_r
            result[word] = result.get(word, F(0)) + coefficient_l * coefficient_r
    return {word: value for word, value in result.items() if value}


zero = {}
identity = {(): F(1)}
amat = {("A",): F(1)}
bmat = {("B",): F(1)}
aminus = scale(amat, -1)


def matmul(left, right):
    return [[add(*(multiply(left[i][k], right[k][j]) for k in range(2))) for j in range(2)] for i in range(2)]


def trace(matrix):
    result = {}
    for word, coefficient in add(matrix[0][0], matrix[1][1]).items():
        if not word:
            canonical, sign = word, 1
        else:
            rotations = [word[i:] + word[:i] for i in range(len(word))]
            reverse = word[::-1]
            reversed_rotations = [reverse[i:] + reverse[:i] for i in range(len(word))]
            canonical = min(rotations + reversed_rotations)
            direct = canonical in rotations
            reflected = canonical in reversed_rotations
            transpose_sign = (-1) ** word.count("A")
            if direct and reflected and transpose_sign == -1:
                continue
            sign = 1 if direct else transpose_sign
        result[canonical] = result.get(canonical, F(0)) + coefficient * sign
    return {word: value for word, value in result.items() if value}


# -D(epsilon)^2 = I + epsilon K1 + epsilon^2 K2 + epsilon^3 K3,
# D = [[-epsilon A, I], [-I-epsilon^2 B, -epsilon A]].
diagonal = add(bmat, scale(multiply(amat, amat), -1))
k = {
    1: [[zero, scale(amat, 2)], [scale(amat, -2), zero]],
    2: [[diagonal, zero], [zero, diagonal]],
    3: [[zero, zero], [scale(add(multiply(amat, bmat), multiply(bmat, amat)), -1), zero]],
}
unit = [[identity, zero], [zero, identity]]


def binomial_half(order):
    coefficient = F(1)
    for j in range(order):
        coefficient *= (F(1, 2) - j) / (j + 1)
    return coefficient


def coefficient_at(order):
    answer = {}
    for count in range(1, order + 1):
        for indices in product((1, 2, 3), repeat=count):
            if sum(indices) != order:
                continue
            matrix = unit
            for index in indices:
                matrix = matmul(matrix, k[index])
            answer = add(answer, scale(trace(matrix), binomial_half(count) / 2))
    return answer


expected = {
    2: {("B",): F(1, 2)},
    4: {("B", "B"): F(-1, 8)},
    6: {("B", "B", "B"): F(1, 16), ("A", "A", "B", "B"): F(1, 16), ("A", "B", "A", "B"): F(-1, 16)},
}
for order in range(1, 7):
    result = coefficient_at(order)
    assert result == expected.get(order, {})
    print(f"epsilon^{order} coefficient of half trace sqrt:", result)
print("General noncommuting trace identities passed through order six.")
