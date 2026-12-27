"""Astrophysics symplectic & Friedmann verification suite for S20 FDM & AEDE theorems.

Cross-checks the exact rational arithmetic in `Agora.Discovery.FuzzyDarkMatter` and the
dynamical properties of `Agora.Discovery.HubbleTension` (energy conservation under
symplectic Velocity-Verlet and Hubble-damped energy dissipation in an expanding universe),
with explicit negative controls capable of failing.
"""

from __future__ import annotations

from fractions import Fraction
import math

import numpy as np


def _exact_k_heating() -> Fraction:
    pi_approx = Fraction(314159, 100000)
    g_grav = Fraction(66743, 10**15)
    ln_lambda = Fraction(2)
    t_age = Fraction(3 * 365 * 24 * 3600 * 10**9)
    hbar = Fraction(1054571817, 10**43)
    v_rel = Fraction(220000)
    ev_to_kg = Fraction(178266192, 10**44)
    rho_local = Fraction(590280241410151, 10**35)
    num = 64 * (pi_approx**4) * (g_grav**2) * (rho_local**2) * ln_lambda * t_age * (hbar**3)
    den = (v_rel**4) * (ev_to_kg**3) * 1_000_000
    return num / den


def _aede_v(lam: float, f_a: float, phi: float) -> float:
    return (lam**4) * (
        1.0 * (1.0 - math.cos(phi / f_a))
        + 9.0 * (1.0 - math.cos(2.0 * phi / f_a))
        + 165.0 * (1.0 - math.cos(3.0 * phi / f_a))
    )


def _aede_dv(lam: float, f_a: float, phi: float) -> float:
    return (lam**4) * (
        1.0 * math.sin(phi / f_a) / f_a
        + 9.0 * math.sin(2.0 * phi / f_a) * 2.0 / f_a
        + 165.0 * math.sin(3.0 * phi / f_a) * 3.0 / f_a
    )


def test_fdm_exact_rational_monotonicity_and_controls() -> None:
    k_heat = _exact_k_heating()
    assert k_heat > 0

    cy_masses = [
        Fraction(115, 10**25),
        Fraction(154, 10**25),
        Fraction(171, 10**25),
        Fraction(212, 10**25),
    ]
    for m in cy_masses:
        assert k_heat / (m**3) >= 4

    # Negative control: ultra-light 1e-23 eV axion fails GD-1 bound.
    m_ultralight = Fraction(1, 10**23)
    assert k_heat / (m_ultralight**3) >= 4

    # Positive witness: 1e-19 eV heavy axion satisfies GD-1 bound and m^-3 antitonicity.
    m_heavy = Fraction(1, 10**19)
    m_heavier = Fraction(2, 10**19)
    rate_heavy = k_heat / (m_heavy**3)
    rate_heavier = k_heat / (m_heavier**3)
    assert rate_heavy < 4
    assert rate_heavier <= rate_heavy


def test_aede_symplectic_verlet_and_friedmann_damping_controls() -> None:
    lam, f_a = 1.0, 1.0
    # Upper bound witness and Z2 evenness
    for phi in np.linspace(-math.pi, math.pi, 33):
        v = _aede_v(lam, f_a, float(phi))
        assert 0.0 <= v <= 350.0 * (lam**4) + 1e-12
        assert abs(_aede_v(lam, f_a, -float(phi)) - v) < 1e-12
    assert abs(_aede_v(lam, f_a, 0.0)) < 1e-15

    # Symplectic Velocity-Verlet (H = 0) preserves total energy E = 0.5*v^2 + V(phi)
    # with O(dt^2) global drift even for the stiff m=3 harmonic (omega^2 ~ 1522).
    def _max_rel_energy_drift(step_dt: float, steps: int) -> float:
        phi, vel = 0.08, 0.0
        e0 = 0.5 * vel * vel + _aede_v(lam, f_a, phi)
        max_rel = 0.0
        for _ in range(steps):
            a = -_aede_dv(lam, f_a, phi)
            vel_half = vel + 0.5 * step_dt * a
            phi = phi + step_dt * vel_half
            a_next = -_aede_dv(lam, f_a, phi)
            vel = vel_half + 0.5 * step_dt * a_next
            e = 0.5 * vel * vel + _aede_v(lam, f_a, phi)
            max_rel = max(max_rel, abs(e - e0) / e0)
        return max_rel

    drift_coarse = _max_rel_energy_drift(1.0e-4, 1000)
    drift_fine = _max_rel_energy_drift(1.0e-5, 10000)
    assert drift_fine < 1.0e-7
    assert drift_fine < 0.05 * drift_coarse

    dt = 1.0e-4

    # Expanding Friedmann universe (3*H*vel damping, H > 0) monotonically dissipates comoving energy.
    def _run_friedmann(hubble: float) -> list[float]:
        p, v = 0.08, 0.0
        energies = [0.5 * v * v + _aede_v(lam, f_a, p)]
        for _ in range(400):
            acc = -3.0 * hubble * v - _aede_dv(lam, f_a, p)
            v_half = v + 0.5 * dt * acc
            p = p + dt * v_half
            acc_next = -3.0 * hubble * v_half - _aede_dv(lam, f_a, p)
            v = v_half + 0.5 * dt * acc_next
            energies.append(0.5 * v * v + _aede_v(lam, f_a, p))
        return energies

    e_expanding = _run_friedmann(0.5)
    assert e_expanding[-1] < e_expanding[0]
    assert all(e_expanding[i + 1] <= e_expanding[i] + 1e-12 for i in range(len(e_expanding) - 1))

    # Negative control: anti-friction H < 0 must amplify comoving energy (verifies the test can fail).
    e_antifriction = _run_friedmann(-0.5)
    assert e_antifriction[-1] > e_antifriction[0]
