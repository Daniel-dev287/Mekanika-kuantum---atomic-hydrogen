# QM Atom — Mekanika Kuantum Atom Hidrogen Pake Python

Proyek kecil-kecilan tapi kece buat ngitung dan nampilin bentuk-bentuk **orbital elektron** di atom hidrogen (alias potensial Coulomb).  
Di sini kita pake **satuan atomik** biar gampang (\(\hbar = m_e = e = 4\pi\epsilon_0 = 1\)).  

---

## Fiturnya
- Rumus energi level jelas:  
  \[
  E_n = -\frac{1}{2n^2} \quad \text{(dalam Hartree)}
  \]
- Fungsi gelombang radial \(R_{nl}(r)\) pake polinomial Laguerre.  
- Bisa munculin spherical harmonics \(Y_{\ell m}(\theta, \phi)\).  
- Probabilitas radial \(P_{nl}(r) = r^2 |R_{nl}(r)|^2\).  
- Visualisasi potongan 2D bentuk orbital \(|\psi_{nlm}(x,y,z)|^2\).  
- CLI simpel biar gampang jalaninnya:  
  ```bash
  qm-atom --n 3 --l 2 --m 0 --plot-slice

## Struktur project
qm-atom/
  ├── pyproject.toml
  ├── requirements.txt
  ├── README.md
  ├── src/
  │   └── qm_atom/
  │       ├── __init__.py
  │       ├── hydrogen.py
  │       ├── grid.py
  │       ├── visualize.py
  │       └── cli.py
  ├── outputs/           # hasil plot/gambar disimpen di sini
  └── notebooks/
      └── ideas.md

## Tutorial cara pake
# (opsional) bikin virtual environment dulu
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

# atau install mode dev biar bisa langsung pake console script
pip install -e .
qm-atom --n 3 --l 2 --m 0 --plot-slice

# coba demo: bakal ngeluarin plot di folder outputs/
python -m qm_atom.cli --demo