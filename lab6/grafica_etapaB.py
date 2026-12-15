import matplotlib.pyplot as plt

RL = [25, 50, 75, 100, 125, 150, 175]
Ipico = [56.571, 42.870, 34.318, 28.516, 24.342, 21.204, 18.765]
Eent = [171.376, 199.965, 211.739, 218.162, 222.206, 224.986, 227.015]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(RL, Ipico, 'o-', color='tab:blue')
ax1.axvline(76.7, color='gray', linestyle=':', label=r'76.7 $\Omega$ (impedancia media)')
ax1.set_xlabel(r'$R_L$ ($\Omega$)')
ax1.set_ylabel(r'$I_{pico}$ (A)')
ax1.set_title('Corriente pico')
ax1.legend()
ax1.grid(alpha=0.3)

ax2.axhspan(170, 230, color='tab:green', alpha=0.12, label=r'200 J $\pm$ 15 %')
ax2.axhline(200, color='gray', linestyle='--', linewidth=1)
ax2.plot(RL, Eent, 'o-', color='tab:red')
ax2.axvline(76.7, color='gray', linestyle=':')
ax2.set_xlabel(r'$R_L$ ($\Omega$)')
ax2.set_ylabel(r'$E_{ent}$ (J)')
ax2.set_title('Energía entregada')
ax2.set_ylim(150, 240)
ax2.legend(loc='lower right')
ax2.grid(alpha=0.3)

plt.tight_layout()
plt.savefig('grafica_etapaB.png', dpi=200)
plt.show()
