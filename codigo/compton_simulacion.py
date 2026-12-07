"""
Efecto Compton en Cristal de Centelleo
Simulacion y resolucion numerica/grafica de las consignas
Energias incidentes: 140 keV, 511 keV, 662 keV, 1000 keV (1 MeV)
"""

import os
import numpy as np
import matplotlib.pyplot as plt

# Configuracion de estilo para graficos de alta calidad
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 13,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.titlesize': 14,
    'lines.linewidth': 2.0,
    'grid.alpha': 0.6,
    'grid.linestyle': '--'
})

# Constantes del problema
E0 = 511.0  # Energia en reposo del electron m_e*c^2 en keV
energias_inc = [140.0, 511.0, 662.0, 1000.0]  # en keV
etiquetas = ['140 keV (Tc-99m)', '511 keV (Aniquilacion)', '662 keV (Cs-137)', '1 MeV (1000 keV)']
colores = ['#1f77b4', '#2ca02c', '#d62728', '#9467bd']

# Vector de angulos en grados y radianes
theta_deg = np.linspace(0, 180, 500)
theta_rad = np.radians(theta_deg)

# Directorio de salida para graficos
output_dir = os.path.dirname(os.path.abspath(__file__))
graficos_dir = os.path.join(output_dir, "graficos")
os.makedirs(graficos_dir, exist_ok=True)

# -------------------------------------------------------------
# Funciones teoricas
# -------------------------------------------------------------
def energia_foton_dispersado(E_gamma, theta_rad, E0=511.0):
    """E_gamma' = E_gamma / (1 + (E_gamma/E0)*(1 - cos(theta)))"""
    alpha = E_gamma / E0
    return E_gamma / (1.0 + alpha * (1.0 - np.cos(theta_rad)))

def energia_electron_dispersado(E_gamma, theta_rad, E0=511.0):
    """E_e = E_gamma - E_gamma'"""
    E_prime = energia_foton_dispersado(E_gamma, theta_rad, E0)
    return E_gamma - E_prime

# -------------------------------------------------------------
# Calculos y tablas
# -------------------------------------------------------------
print("=" * 80)
print("EFECTO COMPTON EN CRISTAL DE CENTELLEO - RESULTADOS NUMERICOS")
print("=" * 80)
print(f"Energia en reposo del electron (E0): {E0:.1f} keV\n")

# Tabla para retrodispersion theta = 180 deg (Consigna c)
print("-" * 80)
print("CONSIGNA (c): RETRODISPERSION (theta = 180 deg, cos(180) = -1)")
print("-" * 80)
print(f"{'E_incidente (keV)':<20} | {'alpha (E/E0)':<15} | {'E_foton 180° (keV)':<22} | {'E_electron 180° (keV)':<22}")
print("-" * 80)

resultados_180 = {}
for E_inc, label in zip(energias_inc, etiquetas):
    alpha = E_inc / E0
    E_foton_180 = energia_foton_dispersado(E_inc, np.pi, E0)
    E_elec_180 = energia_electron_dispersado(E_inc, np.pi, E0)
    resultados_180[E_inc] = (E_foton_180, E_elec_180)
    print(f"{E_inc:<20.1f} | {alpha:<15.4f} | {E_foton_180:<22.4f} | {E_elec_180:<22.4f}")

print("\n" + "-" * 80)
print("CONSIGNA (e): CONTINUO COMPTON Y BORDE COMPTON")
print("-" * 80)
print(f"{'E_incidente':<15} | {'Continuo Compton (keV)':<25} | {'Borde Compton E_C (keV)':<25} | {'Pico Retrodisp. E_foton (keV)':<25}")
print("-" * 80)
for E_inc in energias_inc:
    Ef180, Ee180 = resultados_180[E_inc]
    print(f"{E_inc:<15.1f} | [0.00, {Ee180:.2f}] keV           | {Ee180:<25.2f} | {Ef180:<25.2f}")

# Tabla en varios angulos representativos
angulos_muestra = [0, 30, 45, 60, 90, 120, 135, 180]
print("\n" + "=" * 80)
print("TABLA DETALLADA: ENERGIAS EN FUNCION DEL ANGULO (theta)")
print("=" * 80)
for E_inc, label in zip(energias_inc, etiquetas):
    print(f"\n--- Energia Incidente: {E_inc:.0f} keV ({label}) ---")
    print(f"{'theta (deg)':<12} | {'cos(theta)':<12} | {'E_foton (keV)':<18} | {'E_electron (keV)':<18} | {'Suma (E_f + E_e)':<18}")
    print("-" * 75)
    for ang in angulos_muestra:
        rad = np.radians(ang)
        Ef = energia_foton_dispersado(E_inc, rad, E0)
        Ee = energia_electron_dispersado(E_inc, rad, E0)
        print(f"{ang:<12d} | {np.cos(rad):<12.4f} | {Ef:<18.2f} | {Ee:<18.2f} | {(Ef + Ee):<18.2f}")

# -------------------------------------------------------------
# Grafico A: Energia del foton dispersado vs theta
# -------------------------------------------------------------
fig_a, ax_a = plt.subplots(figsize=(9, 6), dpi=300)
for E_inc, label, col in zip(energias_inc, etiquetas, colores):
    Ef = energia_foton_dispersado(E_inc, theta_rad, E0)
    ax_a.plot(theta_deg, Ef, label=f"$E_\\gamma = {E_inc:.0f}$ keV", color=col)
    # Marcar el punto a 180 deg
    ax_a.plot(180, Ef[-1], marker='o', color=col)
    ax_a.annotate(f"{Ef[-1]:.1f} keV", (180, Ef[-1]), textcoords="offset points", xytext=(-55, 3), fontsize=9, color=col, weight='bold')

ax_a.set_title("Consigna a): Energía del Fotón Dispersado $E_{\\gamma'}$ vs. Ángulo $\\theta$", pad=12)
ax_a.set_xlabel("Ángulo de dispersión $\\theta$ (grados)")
ax_a.set_ylabel("Energía del fotón dispersado $E_{\\gamma'}$ (keV)")
ax_a.set_xlim(0, 180)
ax_a.set_xticks(np.arange(0, 181, 30))
ax_a.grid(True)
ax_a.legend(loc='upper right', frameon=True)
fig_a.tight_layout()
ruta_grafico_a = os.path.join(graficos_dir, "grafico_a_fotones.png")
fig_a.savefig(ruta_grafico_a)
plt.close(fig_a)
print(f"\n[OK] Guardado grafico A en: {ruta_grafico_a}")

# -------------------------------------------------------------
# Grafico B: Energia cinetica del electron dispersado vs theta
# -------------------------------------------------------------
fig_b, ax_b = plt.subplots(figsize=(9, 6), dpi=300)
for E_inc, label, col in zip(energias_inc, etiquetas, colores):
    Ee = energia_electron_dispersado(E_inc, theta_rad, E0)
    ax_b.plot(theta_deg, Ee, label=f"$E_\\gamma = {E_inc:.0f}$ keV", color=col)
    # Marcar el punto a 180 deg (Borde Compton)
    ax_b.plot(180, Ee[-1], marker='s', color=col)
    ax_b.annotate(f"$E_{{e,\\max}} = {Ee[-1]:.1f}$ keV", (180, Ee[-1]), textcoords="offset points", xytext=(-95, -5), fontsize=9, color=col, weight='bold')

ax_b.set_title("Consigna b): Energía Cinética del Electrón Dispersado $E_e$ vs. Ángulo $\\theta$", pad=12)
ax_b.set_xlabel("Ángulo de dispersión $\\theta$ (grados)")
ax_b.set_ylabel("Energía cinética del electrón $E_e$ (keV)")
ax_b.set_xlim(0, 180)
ax_b.set_xticks(np.arange(0, 181, 30))
ax_b.grid(True)
ax_b.legend(loc='upper left', frameon=True)
fig_b.tight_layout()
ruta_grafico_b = os.path.join(graficos_dir, "grafico_b_electrones.png")
fig_b.savefig(ruta_grafico_b)
plt.close(fig_b)
print(f"[OK] Guardado grafico B en: {ruta_grafico_b}")

# -------------------------------------------------------------
# Grafico Comparativo Combinado (Fotones y Electrones en panel 1x2)
# -------------------------------------------------------------
fig_comb, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6), dpi=300)

for E_inc, label, col in zip(energias_inc, etiquetas, colores):
    Ef = energia_foton_dispersado(E_inc, theta_rad, E0)
    Ee = energia_electron_dispersado(E_inc, theta_rad, E0)
    ax1.plot(theta_deg, Ef, label=f"$E_\\gamma = {E_inc:.0f}$ keV", color=col)
    ax2.plot(theta_deg, Ee, label=f"$E_\\gamma = {E_inc:.0f}$ keV", color=col)

ax1.set_title("(a) Fotón Dispersado $E_{\\gamma'}(\\theta)$")
ax1.set_xlabel("Ángulo de dispersión $\\theta$ (°)")
ax1.set_ylabel("Energía $E_{\\gamma'}$ (keV)")
ax1.set_xlim(0, 180)
ax1.set_xticks(np.arange(0, 181, 30))
ax1.grid(True)
ax1.legend()

ax2.set_title("(b) Electrón Dispersado $E_e(\\theta)$ (Recoil)")
ax2.set_xlabel("Ángulo de dispersión $\\theta$ (°)")
ax2.set_ylabel("Energía cinética $E_e$ (keV)")
ax2.set_xlim(0, 180)
ax2.set_xticks(np.arange(0, 181, 30))
ax2.grid(True)
ax2.legend()

fig_comb.suptitle("Dispersión Compton: Balance de Energía Fotón-Electrón", fontsize=15)
fig_comb.tight_layout()
ruta_grafico_comb = os.path.join(graficos_dir, "grafico_comparativo.png")
fig_comb.savefig(ruta_grafico_comb)
plt.close(fig_comb)
print(f"[OK] Guardado grafico comparativo en: {ruta_grafico_comb}")

# -------------------------------------------------------------
# Grafico E: Espectro y Continuo Compton esquematico
# -------------------------------------------------------------
fig_e, axes = plt.subplots(2, 2, figsize=(13, 9), dpi=300)
axes = axes.flatten()

for idx, (E_inc, label, col) in enumerate(zip(energias_inc, etiquetas, colores)):
    ax = axes[idx]
    Ef180, Ee180 = resultados_180[E_inc]
    
    # Simular una distribucion diferencial dsigma/dEe para ilustrar el continuo
    # usando la formula de Klein-Nishina en funcion de la energia del electron
    e_axis = np.linspace(0.001, Ee180, 400)
    s = e_axis / E_inc
    alpha = E_inc / E0
    # Klein-Nishina diferencial aproximada:
    # dsigma/ds ~ 2 + (s/(1-s))^2 * (1/alpha^2 + (1-s) - 2/alpha * (1-s)/s )
    # Forma analitica clasica dsigma/dEe
    term = s / (alpha * (1.0 - s))
    ds_de = 1.0 + ((1.0 - s)**2) + (s**2 / (1.0 - s)) * (1.0 - 2.0 / (alpha * (1.0 - s)) + 1.0 / (alpha**2 * (1.0 - s)**2))
    # normalizar para visualizacion
    ds_de = np.maximum(ds_de, 0)
    ds_de = ds_de / np.max(ds_de)
    
    ax.fill_between(e_axis, 0, ds_de, color=col, alpha=0.35, label='Continuo Compton')
    ax.plot(e_axis, ds_de, color=col, lw=2)
    
    # Linea de Borde Compton
    ax.axvline(Ee180, color='black', linestyle='--', lw=2, label=f'Borde Compton ({Ee180:.1f} keV)')
    
    # Foto-pico esquematico (si hubiera absorcion total) para referencia
    ax.plot([E_inc, E_inc], [0, 1.4], color='darkred', linestyle='-', lw=2.5, label=f'Fotopico ($E_\\gamma={E_inc:.0f}$ keV)')
    
    # Anotaciones
    ax.annotate(f"Borde Compton\n$E_C = {Ee180:.1f}$ keV", 
                xy=(Ee180, 0.8), xytext=(Ee180 * 0.55, 1.1),
                arrowprops=dict(facecolor='black', shrink=0.08, width=1, headwidth=6),
                fontsize=9, weight='bold')
    
    ax.set_title(f"Espectro Compton para $E_\\gamma = {E_inc:.0f}$ keV", fontsize=11, weight='bold')
    ax.set_xlabel("Energía depositada en el cristal (keV)")
    ax.set_ylabel("Cuentas relativas (u.a.)")
    ax.set_xlim(0, E_inc * 1.1)
    ax.set_ylim(0, 1.5)
    ax.grid(True)
    ax.legend(loc='upper right', fontsize=8)

fig_e.suptitle("Consigna e): Extensión del Continuo Compton y Borde Compton en Cristal de Centelleo", fontsize=14)
fig_e.tight_layout()
ruta_grafico_e = os.path.join(graficos_dir, "grafico_e_espectros_continuo.png")
fig_e.savefig(ruta_grafico_e)
plt.close(fig_e)
print(f"[OK] Guardado grafico de espectros en: {ruta_grafico_e}")
print("\n¡Simulacion y generacion de graficos completada exitosamente!")

