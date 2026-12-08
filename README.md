# 3d-space-truss-fem
Python FEM analysis of a 3D space truss (cube tower with a pyramid apex): stiffness assembly, displacements, strain energy and deformed-shape plot with NumPy and Matplotlib.
# 3D Space Truss Analysis (Direct Stiffness Method)

Python program for the static analysis of a 3D pin-jointed truss: a unit-cube
tower of 8 base and top nodes with a pyramid apex (9 nodes, 18 bars). Written
while learning Python and the finite element method.

## What it does
- Builds each bar's 6x6 stiffness matrix from its direction cosines, E, A and L
- Assembles the global stiffness matrix (3 DOFs per node)
- Applies supports by solving only for the free DOFs
- Applies a load at the apex node and solves K u = F
- Computes the strain energy
- Plots the original truss, the load arrow and the deformed shape (magnified)

## Requirements
Python 3, NumPy, Matplotlib

    pip install numpy matplotlib

## Usage
Edit the nodes, members, E, A, supports and load at the top of the script,
then run:

    python 3d_truss_2.py

## Notes
- Use consistent units (E in Pa, A in m^2, lengths in m, loads in N).
- Displacements are magnified for plotting; the scale factor is set in the code.
- The structure must be stable: check that the reduced stiffness matrix has
  full rank, otherwise the truss is a mechanism.

## Planned
- Support reactions and member forces
- Size optimisation of the bar areas with scipy.optimize
