"""Check the two-phase crossover without truncating the continuum tail."""

from math import log, pi

import numpy as np
from scipy.optimize import brentq, root
from scipy.special import entr, roots_legendre


def environment_entropy(moment):
    small = (1 - np.linalg.norm(moment)) / 2
    return entr(small) + entr(1 - small)


def multiplier(moment):
    radius = np.linalg.norm(moment)
    return moment if radius == 0 else moment * np.arctanh(radius) / radius


def continuum_trial(separation, order):
    period = 2 * pi / separation
    nodes, weights = roots_legendre(order)
    x = (1 + nodes) * period / 2
    weights = weights * period / 2
    phase = np.column_stack((np.cos(separation * x), np.sin(separation * x)))

    def statistics(rate, tilt):
        mass = weights * np.exp(-rate * x + phase @ tilt)
        total = mass.sum()
        normalized = mass / total
        first_period_mean = normalized @ x
        mean = first_period_mean + period / np.expm1(rate * period)
        log_normalizer = np.log(total) - np.log(-np.expm1(-rate * period))
        return mean, normalized @ phase, log_normalizer

    def unit_mean(tilt):
        rate = brentq(lambda rate: statistics(rate, tilt)[0] - 1, 0.01, 16)
        _, moment, log_normalizer = statistics(rate, tilt)
        return rate, moment, log_normalizer

    thermal_moment = np.array([1, separation]) / (1 + separation**2)
    solution = root(
        lambda tilt: tilt - multiplier(unit_mean(tilt)[1]),
        multiplier(thermal_moment),
        tol=1e-11,
    )
    rate, moment, log_normalizer = unit_mean(solution.x)
    residual = np.linalg.norm(solution.x - multiplier(moment))
    if residual > 1e-9:
        raise AssertionError(f"Stationarity error {residual} at c={separation}")

    entropy = rate + log_normalizer - solution.x @ moment
    value = (entropy - environment_entropy(moment)) / log(2)
    gap_bound = (1 + np.linalg.norm(moment)) * residual / log(2)
    thermal = (1 - environment_entropy(thermal_moment)) / log(2)
    return value, gap_bound, thermal


def check_two_phase():
    for separation in (0.25, 0.5, 1.0, 2.0, 4.0, 16.0):
        value, residual_bound, thermal = continuum_trial(separation, order=160)
        independent, _, _ = continuum_trial(separation, order=240)
        if abs(value - independent) > 1e-9 or value <= thermal:
            raise AssertionError(f"Crossover check failed at c={separation}")
        if separation == 1 and abs(value - 0.89508888) > 1e-8:
            raise AssertionError("Unexpected crossover offset at c=1.")
        print(
            f"Two phases c={separation:>5g}: offset {value:.8f} bits; "
            f"thermal {thermal:.8f} bits; residual bound {residual_bound:.2g} bits"
        )

    value, _, _ = continuum_trial(64, order=160)
    high_separation_coefficient = 64**2 * (value * log(2) - 1 + log(2))
    if abs(high_separation_coefficient - 1) > 0.02:
        raise AssertionError("Large-separation coefficient check failed.")
    print(f"Large-separation coefficient check: {high_separation_coefficient:.8f}")


if __name__ == "__main__":
    check_two_phase()
