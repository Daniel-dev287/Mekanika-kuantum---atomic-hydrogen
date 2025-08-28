#buat ngeajalanin program dan menyimpan plot

import argparse
import os
from .visualize import plot_radial, plot_density_slice

def main():
    p = argparse.ArgumentParser(description="Hydrogen-like atom QM visualizer (atomic units)")
    p.add_argument("--n", type=int, default=1)
    p.add_argument("--l", type=int, default=0)
    p.add_argument("--m", type=int, default=0)
    p.add_argument("--rmax", type=float, default=40.0)
    p.add_argument("--nr", type=int, default=2000)
    p.add_argument("--xmax", type=float, default=30.0)
    p.add_argument("--nx", type=int, default=300)
    p.add_argument("--plane", type=str, choices=["x","y","z"], default="z")
    p.add_argument("--plane-value", type=float, default=0.0)
    p.add_argument("--outdir", type=str, default=os.path.join(os.getcwd(), "outputs"))
    p.add_argument("--plot-radial", action="store_true")
    p.add_argument("--plot-slice", action="store_true")
    p.add_argument("--demo", action="store_true", help="Generate a demo set of figures")
    args = p.parse_args()

    os.makedirs(args.outdir, exist_ok=True)

    if args.demo:
        plot_radial(1,0, savepath=os.path.join(args.outdir, "radial_n1_l0.png"))
        plot_radial(2,0, savepath=os.path.join(args.outdir, "radial_n2_l0.png"))
        plot_radial(2,1, savepath=os.path.join(args.outdir, "radial_n2_l1.png"))
        plot_density_slice(3,2,0, savepath=os.path.join(args.outdir, "density_slice_n3_l2_m0.png"))
        print(f"Demo figures saved to {args.outdir}")
        return

    if args.plot_radial:
        plot_radial(args.n, args.l, rmax=args.rmax, nr=args.nr,
                    savepath=os.path.join(args.outdir, f"radial_n{args.n}_l{args.l}.png"))
    if args.plot_slice:
        plot_density_slice(args.n, args.l, args.m, xmax=args.xmax, nx=args.nx,
                           plane=args.plane, plane_value=args.plane_value,
                           savepath=os.path.join(args.outdir, f"density_slice_n{args.n}_l{args.l}_m{args.m}.png"))

if __name__ == "__main__":
    main()
