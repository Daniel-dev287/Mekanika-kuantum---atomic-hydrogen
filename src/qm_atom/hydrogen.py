#program ini untuk menghitung fungsi gelombang hidrogen
# menggunakan satuan atom (a.u)
# referensi: Griffiths, Introduction to Quantum Mechanics, 2nd Ed, 200

from typing import Tuple
import numpy as np
from scipy.special import genlaguerre, sph_harm, factorial

def energy_n(n: int) -> float:
    if n < 1:
        raise ValueError("n must be >= 1")
    return -0.5 / (n**2)

def _rho(n: int, r: np.ndarray) -> np.ndarray:
    return 2.0 * r / n

def radial_wavefunction(n: int, l: int, r: np.ndarray) -> np.ndarray:
    if n < 1 or l < 0 or l >= n:
        raise ValueError("Require n>=1, 0<=l<=n-1")
    rho = _rho(n, r)
    L = genlaguerre(n - l - 1, 2*l + 1)(rho)
    pref = np.sqrt((2.0 / n)**3 * factorial(n - l - 1) / (2*n * factorial(n + l)))
    R = pref * np.exp(-rho/2.0) * rho**l * L
    return R

def spherical_harmonic(l: int, m: int, theta: np.ndarray, phi: np.ndarray) -> np.ndarray:
    if abs(m) > l:
        raise ValueError("|m|<=l")
    return sph_harm(m, l, phi, theta)

def psi_nlm(n: int, l: int, m: int, x: np.ndarray, y: np.ndarray, z: np.ndarray) -> np.ndarray:
    r = np.sqrt(x*x + y*y + z*z)
    theta = np.arccos(np.clip(np.where(r==0, 1.0, z / np.where(r==0, 1.0, r)), -1.0, 1.0))
    phi = np.arctan2(y, x) % (2*np.pi)
    R = radial_wavefunction(n, l, r)
    Y = spherical_harmonic(l, m, theta, phi)
    return R * Y

def radial_probability(n: int, l: int, r: np.ndarray) -> np.ndarray:
    R = radial_wavefunction(n, l, r)
    return (r**2) * (np.abs(R)**2)
