import numpy as np
from numpy import *
from scipy import *
import matplotlib.pyplot as plt


E = np.full(18,210e9)  #young's modulus
A = np.full(18,100)        #Areas
# node coordinates: node 1 and node 2 fixed (base), node 3 free (top)
nodes = np.array([
    [0, 0, 0],
    [1, 0, 0],
    [1, 1, 0],
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 1],
    [0.5,0.5,2]
])

members = [(0,1),(1,2),(2,3),(3,1),(0,4),(1,5),(2,6),(3,7),(4,5),(5,6),(6,7),(7,4),(0,6),(1,7),(8,4),(8,5),(8,6),(8,7)]

K = np.zeros((27,27))
U = np.zeros(27)

for m,(i,j) in enumerate(members):
    dx = nodes[j,0] - nodes[i,0]
    dy = nodes[j,1] - nodes[i,1]
    dz = nodes[j,2] - nodes[i,2]

    l = np.sqrt(dx**2 + dy**2 + dz**2)
    a,b,c= dx/l,dy/l,dz/l
    B = np.array([[a ** 2, a * b, a * c],
                  [a * b, b ** 2, b * c],
                  [a * c, b * c, c ** 2]])
    k = np.block([[B, -B], [-B, B]]) * (A[m] * E[m] / l)
    dofs = [3 * i, 3 * i + 1, 3 * i + 2, 3 * j, 3 * j + 1, 3 * j + 2]
    K[np.ix_(dofs, dofs)] += k

print("K:\n", K)
free = [3,4,5,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26]

force_full = np.zeros(27)
node = 8
force_full[3*node:3*node+2] = [-100,100]

K_reduced = K[np.ix_(free,free)]
d = np.linalg.solve(K_reduced,force_full[free])

print("deflection:\n", d)
print("K_reduced:\n", K_reduced)

G = np.transpose(force_full[free])
strain_energy = 0.5*(G @ d)
print("strain_energy:\n", strain_energy)

fig = plt.figure()
ax = fig.add_subplot(projection="3d")

for m,(i,j) in enumerate(members):
    x = [nodes[i,0],nodes[j,0]]
    y = [nodes[i,1],nodes[j,1]]
    z = [nodes[i,2],nodes[j,2]]

    ax.plot(x,y,z,color="red",linewidth=2)

ax.text(0.5,0.5,2,"141.4")
ax.quiver(0.5,0.5,2,-100,100,0,color="green",linewidth=3)

d = d.reshape(-1)
U[free] = d                          # put the free displacements into the full vector
scale = 0.2 / max(abs(U))            # largest movement is drawn as 0.2 units
U = scale * U                        # magnify all 27 entries

node_def = nodes + U.reshape(9, 3)   # original position + magnified displacement

for m,(i,j) in enumerate(members):
    x = [node_def[i,0],node_def[j,0]]
    y = [node_def[i,1],node_def[j,1]]
    z = [node_def[i,2],node_def[j,2]]
    ax.plot(x,y,z,color="blue",linewidth=2)

plt.show()







