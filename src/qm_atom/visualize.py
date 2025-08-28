# File utama untuk membuat plot dari simulasi mekanika kuantum nya
# sebernya mau pakai math cuman ribet jadi ya pakai numpy aja

from typing import Tuple, Optional
import numpy as np
import matplotlib.pyplot as plt
from .hydrogen import energy_n, radial_probability, psi_nlm
from .grid import radial_grid, cartesian_grid

def plot_radial(n: int, l: int, rmax: float = 40.0, nr: int = 2000, savepath: Optional[str] = None):
    r = radial_grid(rmax, nr)
    P = radial_probability(n, l, r)
    plt.figure()
    plt.plot(r, P)
    plt.xlabel("r (a0)")
    plt.ylabel(r"$P_{nl}(r) = r^2 |R_{nl}(r)|^2$")
    plt.title(f"Hydrogen radial probability: n={n}, l={l}, E={energy_n(n):.6f} Ha")
    if savepath:
        plt.savefig(savepath, bbox_inches="tight", dpi=150)
    else:
        plt.show()
    plt.close()

def plot_density_slice(n: int, l: int, m: int, xmax: float = 30.0, nx: int = 400,
                    plane: str = "z", plane_value: float = 0.0, savepath: Optional[str] = None):
    X, Y, Z = cartesian_grid(xmax, nx, plane, plane_value)
    psi = psi_nlm(n, l, m, X, Y, Z)
    rho = np.abs(psi)**2
    extent = (-xmax, xmax, -xmax, xmax)
    plt.figure()
    plt.imshow(rho, origin="lower", extent=extent, interpolation="bilinear")
    plt.xlabel(f"{'x' if plane!='x' else 'y'} (a0)")
    plt.ylabel(f"{'y' if plane!='y' else 'x'} (a0)")
    plt.title(f"|psi|^2 slice (plane={plane}={plane_value}): n={n}, l={l}, m={m}")
    plt.colorbar(label="Probability density")
    if savepath:
        plt.savefig(savepath, bbox_inches="tight", dpi=150)
    else:
        plt.show()
    plt.close()
