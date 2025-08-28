import numpy as np

def radial_grid(rmax: float = 40.0, nr: int = 2000):
    r = np.linspace(1e-6, rmax, nr)
    return r

def cartesian_grid(xmax: float = 30.0, nx: int = 300, plane: str = "z", plane_value: float = 0.0):
    x = np.linspace(-xmax, xmax, nx)
    y = np.linspace(-xmax, xmax, nx)
    X, Y = np.meshgrid(x, y, indexing='xy')
    if plane == "z":
        Z = np.full_like(X, plane_value)
    elif plane == "y":
        Z = Y.copy()
        Y = np.full_like(X, plane_value)
    elif plane == "x":
        Z = X.copy()
        X = np.full_like(Z, plane_value)
    else:
        raise ValueError("plane must be 'x', 'y', or 'z'")
    return X, Y, Z
