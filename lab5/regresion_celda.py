import numpy as np
import matplotlib.pyplot as plt

meses = np.array([0, 2, 4, 6, 8, 10, 12])
s = np.array([10.02, 9.71, 9.49, 9.18, 8.95, 8.64, 8.41])

m, b = np.polyfit(meses, s, 1)
r2 = np.corrcoef(meses, s)[0, 1] ** 2

rg = 1e3
rf_max = 30e3
s_min = 0.21 / (1 + rf_max / rg) * 1e3
mes_reemplazo = (s_min - b) / m

print(f"Recta: S = {b:.4f} + ({m:.4f})·mes   [mV]")
print(f"R² = {r2:.4f}")
print(f"Pérdida de señal = {-m:.4f} mV/mes")
print(f"Smín = {s_min:.3f} mV")
print(f"Mes estimado de reemplazo = {mes_reemplazo:.1f}")

x_aj = np.linspace(0, 12, 50)
x_ext = np.linspace(12, mes_reemplazo, 50)

plt.figure(figsize=(8, 4.6))
plt.plot(meses, s, "o", label="Registro (Tabla 6)")
plt.plot(x_aj, m * x_aj + b, label=f"S = {b:.3f} − {-m:.4f}·mes (R² = {r2:.4f})")
plt.plot(x_ext, m * x_ext + b, "--", label="Extrapolación")
plt.axhline(s_min, linestyle=":", color="red", label=f"Smín = {s_min:.2f} mV")
plt.plot(mes_reemplazo, s_min, "s", color="red")
plt.xlabel("Meses desde la instalación de la celda")
plt.ylabel("Señal de la celda en aire, S (mV)")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("tendencia_celda.png", dpi=200)
plt.show()
