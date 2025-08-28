# QM Atom — Mekanika Kuantum Atom Hidrogen Pake Python

Gw Lagi buat proyek kecil-kecilan buat ngitung dan nampilin bentuk-bentuk **orbital elektron** di atom hidrogen (alias potensial Coulomb),
Di sini kita pake **satuan atomik** https://github.com/Daniel-dev287/Mekanika-kuantum---atomic-hydrogen/blob/main/README.md

---

## Fiturnya
- energi level jelas  
- Fungsi gelombang radial pake polinomial Laguerre.  
- Bisa munculin spherical harmonics.  
- Probabilitas radial.  
- Visualisasi potongan 2D bentuk orbital.  
- CLI simpel biar gampang jalaninnya:  
  ```bash
  qm-atom --n 3 --l 2 --m 0 --plot-slice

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
