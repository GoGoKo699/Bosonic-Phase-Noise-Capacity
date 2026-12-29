"""Finite tests of the entropy identity and the two source examples."""

import numpy as np
from numpy.polynomial.legendre import leggauss


def relative_entropy_bits(rho, probabilities):
    """D(rho || diag(p)), using equality of the two diagonals."""
    eig = np.linalg.eigvalsh(rho)
    if eig.min() <= 0 or np.max(abs(rho.diagonal() - probabilities)) > 1e-12:
        raise AssertionError("Nonpositive matrix or inconsistent diagonal")
    return eig @ np.log2(eig) - probabilities @ np.log2(probabilities)


def test_squares():
    """Compare completed squares against direct spectra, including holes in p."""
    theta = 2*np.pi*np.arange(1024)/1024
    f = 1 + .4*np.cos(theta) + .17*np.sin(2*theta)
    nodes, weights = leggauss(64)
    worst = 0.0
    for levels, p in [([0, 1, 4], [.1, .7, .2]),
                      ([0, 3], [.05, .95]),
                      ([0, 1, 2, 4], [.02, .13, .6, .25])]:
        p = np.asarray(p)
        phi = np.sqrt(p[:, None])*np.exp(-1j*np.outer(levels, theta))
        rho = (phi*f) @ phi.conj().T / theta.size
        entropy = relative_entropy_bits(rho, p)
        if levels == [0, 3]:
            # The density has no third harmonic. The whole ceiling is lost.
            np.testing.assert_allclose(entropy, 0, atol=1e-12, rtol=0)
        direct = np.mean(f*np.log(f)) - entropy*np.log(2)
        eig, u = np.linalg.eigh(rho)
        delta = u.conj().T @ (rho - np.diag(p))
        integral = 0.0
        for node, weight in zip(nodes, weights):
            t = (node + 1)/2
            g = (f - 1)/(1 - t + t*f)
            x = u @ (delta/((1-t)*p + t*eig[:, None]))
            left = np.sum(abs(x @ phi - g*phi)**2, axis=0)
            right = np.sum(abs(x.conj().T @ phi - g*phi)**2, axis=0)
            integral += weight/2*(1-t)*np.mean((1-t)*left + t*f*right)
        np.testing.assert_allclose(integral, direct, atol=1e-11, rtol=0)
        worst = max(worst, abs(integral-direct))
    print(f"Shortfall squares: 3 cases passed, max residual {worst:.3g} nats")


def examples():
    """Directly diagonalize the finite Toeplitz matrices of two known laws."""
    theta = 2*np.pi*np.arange(4096)/4096
    smooth = 1 + .5*np.cos(theta)
    step = np.array([1.5, .5])
    ceilings = [np.mean(f*np.log2(f)) for f in (smooth, step)]
    print("Shortfall in qubits per use: E  smooth-flat smooth-sine jump-flat jump-sine")
    for energy in (16, 32, 64):
        length = 2*energy + 1
        n = np.arange(length)
        diff = n[:, None] - n
        smooth_t = np.eye(length) + .25*(abs(diff) == 1)
        # Half the sign of cos(theta) has coefficient sin(pi*j/2)/(pi*j).
        jump_t = np.eye(length) + .5*np.sinc(diff/2)*(diff != 0)
        flat = np.full(length, 1/np.sqrt(length))
        sine = np.sqrt(2/(length+1))*np.sin(np.pi*(n+1)/(length+1))
        data = []
        for toeplitz, ceiling in zip((smooth_t, jump_t), ceilings):
            gaps = []
            for q in (flat, sine):
                p = q*q
                np.testing.assert_allclose([p.sum(), p@n], [1, energy],
                                           atol=1e-11, rtol=0)
                rho = q[:, None]*toeplitz*q
                gaps.append(ceiling - relative_entropy_bits(rho, p))
            if not 0 < gaps[1] < gaps[0]:
                raise AssertionError((energy, gaps))
            data.extend(gaps)
        print(f"{energy:2}", *(f"{x:.9f}" for x in data))


def check_shortfall():
    test_squares()
    examples()


if __name__ == "__main__":
    check_shortfall()
