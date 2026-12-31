"""Check the discrete folding, optical twirl and finite-resolution entropy arithmetic."""
import cmath
import math
from collections import Counter
from itertools import product


def entropy(c):
    total = sum(c.values())
    return sum(v / total * math.log2(total / v) for v in c.values())


def check():
    for r in range(1, 8):
        n = 3**r
        words = [sum(d * 3**i for i, d in enumerate(ds)) for ds in product((0, 1), repeat=r)]
        raw, old, new = Counter(), Counter(), Counter()
        for a, b in product(words, repeat=2):
            j = (2 * (a + b)) % n
            raw[j] += 1
            # Arbitrary deterministic continuation with 0 <= Z <= 1.
            numer = 2 * (2 * a * n + 2 * b) + 1
            for q, c in ((n, old), (n + 1, new)):
                index = (q * numer // (2 * n)) % n
                c[index] += 1
            assert (index - j) % n <= 2
        assert abs(entropy(raw) - 1.5 * r) < 1e-10
        assert abs(entropy(old) - r) < 1e-10
        assert abs(entropy(new) - 1.5 * r) <= math.log2(3) + 1e-10
    for q in range(2, 16):
        for j, k in product(range(3 * q), repeat=2):
            kernel = sum(cmath.exp(2j * math.pi * (j - k) * h / q) for h in range(q)) / q
            phase = cmath.exp(-1j * math.pi * (j*j - k*k) / q)
            assert abs(kernel * (phase - (-1)**(j-k))) < 1e-10
    print("Verified ternary folds through seven digits and optical twirls for q=2,...,15.")


if __name__ == "__main__":
    check()
