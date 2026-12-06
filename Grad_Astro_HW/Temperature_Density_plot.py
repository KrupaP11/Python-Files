import numpy as np
import matplotlib.pyplot as plt

mass = np.array([50, 10, 1, 0.1])
T_c = 10**np.array([7.6, 7.5, 7.2, 6.6])
rho_c = 10**np.array([0.3, 0.8, 2.0, 2.8])

plt.plot(rho_c, T_c, marker ="o")

for m, T, rho in zip(mass, T_c, rho_c):
    plt.annotate(f"{m:g} M$_\\odot$",
                 xy=(rho, T),
                 xytext=(5, 5), textcoords="offset points")

plt.xlabel(r"$\rho_c$")
plt.ylabel(r"$T_c$")
plt.savefig("./T_vs_rho_linear.png", dpi=150, bbox_inches="tight")