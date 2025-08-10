import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def bloch_coords_from_state(statevec, qubit_index=0, num_qubits=1):
    # compute reduced density for qubit_index (works for small systems)
    # build density matrix
    psi = statevec.state
    rho = np.outer(psi, np.conj(psi))
    # trace out other qubits (naive)
    # for 2 qubits only: reduce to single qubit
    n = statevec.num_qubits
    if n == 1:
        r = np.array([[rho[0,0], rho[0,1]],[rho[1,0], rho[1,1]]])
    elif n == 2:
        # mapping indices
        r = np.zeros((2,2), dtype=complex)
        for a in range(2):
            for b in range(2):
                for k in range(2):
                    i = a + 2*k
                    j = b + 2*k
                    r[a,b] += rho[i,j]
    else:
        raise NotImplementedError("reduction implemented for up to 2 qubits in demo")
    # Bloch vector
    x = 2*np.real(r[0,1])
    y = 2*np.imag(r[1,0])
    z = np.real(r[0,0]-r[1,1])
    return x, y, z

def plot_bloch(statevec, qubit_index=0, filename='bloch.png'):
    x,y,z = bloch_coords_from_state(statevec, qubit_index, statevec.num_qubits)
    fig = plt.figure(figsize=(4,4))
    ax = fig.add_subplot(111, projection='3d')
    # sphere
    u, v = np.mgrid[0:2*np.pi:200j, 0:np.pi:100j]
    xs = np.cos(u)*np.sin(v)
    ys = np.sin(u)*np.sin(v)
    zs = np.cos(v)
    ax.plot_wireframe(xs, ys, zs, color="lightgray", linewidth=0.3, alpha=0.5)
    # vector
    ax.quiver(0,0,0, x, y, z, length=1, color='r')
    ax.set_xlim([-1,1]); ax.set_ylim([-1,1]); ax.set_zlim([-1,1])
    ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
    plt.savefig(filename)
    plt.close(fig)
