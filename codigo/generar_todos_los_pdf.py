r"""
Generador de reportes PDF para la resolucion y los despejes del Efecto Compton
Crea en la carpeta R&R:
- 'Resolucion_Efecto_Compton.pdf' (respuestas directas a las consignas con graficos y tablas)
- 'Despejes_Efecto_Compton.pdf' (demostracion y despejes matematicos paso a paso con resumen de formulas)
"""

import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.image as mpimg

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf_resolucion = os.path.join(base_dir, "Resolucion_Efecto_Compton.pdf")
pdf_despejes = os.path.join(base_dir, "Despejes_Efecto_Compton.pdf")

# -----------------------------------------------------------------------------
# 1. GENERAR: Despejes_Efecto_Compton.pdf
# -----------------------------------------------------------------------------
with PdfPages(pdf_despejes) as pdf:
    # Pagina 1: Deduccion paso a paso
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    fig.patch.set_facecolor('white')
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis('off')

    ax.text(0.5, 0.94, "DEDUCCIÓN MATEMÁTICA Y DESPEJES: EFECTO COMPTON", fontsize=14, weight='bold', ha='center', color='#1a365d')
    ax.text(0.5, 0.92, "Autor: Adriel Levy  |  Carrera: Ingeniería Médica  |  Universidad Favaloro", fontsize=10, style='italic', ha='center', color='#2b6cb0')
    ax.plot([0.08, 0.92], [0.905, 0.905], color='#2b6cb0', lw=1.5)

    despeje_p1 = (
        r"$\mathbf{1.\ Definicion\ del\ Sistema\ Fisico:}$" + "\n"
        r"• Foton incidente: $E_\gamma,\ p_\gamma = E_\gamma / c$." + "\n"
        r"• Electron en reposo: $E_0 = m_e c^2 = 511\ \mathrm{keV},\ p_e = 0$." + "\n"
        r"• Foton dispersado: $E_{\gamma'},\ p_{\gamma'} = E_{\gamma'} / c$ (desviado un angulo $\theta$)." + "\n"
        r"• Electron dispersado: $E_{e,\mathrm{tot}} = E_e + m_e c^2,\ p_e'$ ($E_e$ es su energia cinetica)." + "\n\n"
        r"$\mathbf{2.\ Conservacion\ de\ Energia\ Total:}$" + "\n"
        r"$E_\gamma + m_e c^2 = E_{\gamma'} + E_{e,\mathrm{tot}} \quad \Rightarrow \quad E_{e,\mathrm{tot}} = (E_\gamma - E_{\gamma'}) + m_e c^2, \qquad E_e = E_\gamma - E_{\gamma'}$" + "\n\n"
        r"$\mathbf{3.\ Conservacion\ de\ Momento\ Lineal\ y\ Producto\ Escalar:}$" + "\n"
        r"$\vec{p}_\gamma = \vec{p}_{\gamma'} + \vec{p}_e' \quad \Rightarrow \quad \vec{p}_e' = \vec{p}_\gamma - \vec{p}_{\gamma'}$" + "\n"
        r"$|\vec{p}_e'|^2 = |\vec{p}_\gamma|^2 + |\vec{p}_{\gamma'}|^2 - 2 (\vec{p}_\gamma \cdot \vec{p}_{\gamma'}) = p_\gamma^2 + p_{\gamma'}^2 - 2 p_\gamma p_{\gamma'} \cos\theta$" + "\n"
        r"$\Rightarrow \ (p_e' c)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta \quad \mathrm{[Ecuacion\ A]}$" + "\n\n"
        r"$\mathbf{4.\ Relacion\ Invariante\ Relativista\ del\ Electron:}$" + "\n"
        r"$E_{e,\mathrm{tot}}^2 = (p_e' c)^2 + (m_e c^2)^2 \quad \Rightarrow \quad (p_e' c)^2 = E_{e,\mathrm{tot}}^2 - (m_e c^2)^2 \quad \mathrm{[Ecuacion\ B]}$" + "\n\n"
        r"$\mathbf{5.\ Igualacion\ e\ Integracion\ Algebraica\ Detallada:}$" + "\n"
        r"$\left[(E_\gamma - E_{\gamma'}) + m_e c^2\right]^2 - (m_e c^2)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$" + "\n"
        r"$(E_\gamma - E_{\gamma'})^2 + 2(E_\gamma - E_{\gamma'})(m_e c^2) + (m_e c^2)^2 - (m_e c^2)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$" + "\n"
        r"$E_\gamma^2 - 2 E_\gamma E_{\gamma'} + E_{\gamma'}^2 + 2(E_\gamma - E_{\gamma'})(m_e c^2) = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$" + "\n"
        r"$-2 E_\gamma E_{\gamma'} + 2(E_\gamma - E_{\gamma'})(m_e c^2) = -2 E_\gamma E_{\gamma'} \cos\theta$" + "\n"
        r"$(E_\gamma - E_{\gamma'})(m_e c^2) = E_\gamma E_{\gamma'}(1 - \cos\theta)$" + "\n"
        r"$\frac{E_\gamma - E_{\gamma'}}{E_\gamma E_{\gamma'}} = \frac{1 - \cos\theta}{m_e c^2} \quad \Rightarrow \quad \frac{1}{E_{\gamma'}} - \frac{1}{E_\gamma} = \frac{1 - \cos\theta}{E_0}$" + "\n"
        r"$\frac{1}{E_{\gamma'}} = \frac{E_0 + E_\gamma(1 - \cos\theta)}{E_\gamma E_0} \quad \Rightarrow \quad \mathbf{E_{\gamma'}(\theta) = \frac{E_\gamma}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} = \frac{E_\gamma}{1 + \alpha(1 - \cos\theta)}}$" + "\n\n"
        r"$\mathbf{6.\ Despeje\ de\ la\ Energia\ Cinetica\ del\ Electron\ E_e(\theta):}$" + "\n"
        r"$E_e(\theta) = E_\gamma - E_{\gamma'}(\theta) = E_\gamma \left[1 - \frac{1}{1 + \alpha(1 - \cos\theta)}\right] = \mathbf{\frac{E_\gamma^2(1 - \cos\theta)}{E_0 + E_\gamma(1 - \cos\theta)} = E_\gamma \left[\frac{\alpha(1 - \cos\theta)}{1 + \alpha(1 - \cos\theta)}\right]}$"
    )
    ax.text(0.08, 0.88, despeje_p1, fontsize=8.6, va='top', family='serif', linespacing=1.28)
    ax.text(0.5, 0.03, "Página 1 / 2 — Despejes Matemáticos del Efecto Compton", fontsize=8, ha='center', color='gray')
    pdf.savefig(fig)
    plt.close(fig)

    # Pagina 2: Demostracion de derivadas y Resumen de formulas
    fig2 = plt.figure(figsize=(8.5, 11), dpi=300)
    fig2.patch.set_facecolor('white')
    ax2 = fig2.add_axes([0, 0, 1, 1])
    ax2.axis('off')

    ax2.text(0.5, 0.94, "DEMOSTRACIÓN DE EXTREMOS Y FÓRMULAS UTILIZADAS", fontsize=14, weight='bold', ha='center', color='#1a365d')
    ax2.plot([0.08, 0.92], [0.915, 0.915], color='#2b6cb0', lw=1.5)

    despeje_p2 = (
        r"$\mathbf{7.\ Demostracion\ Analitica\ de\ Extremos\ Mediante\ Derivadas:}$" + "\n\n"
        r"• $\mathbf{Derivada\ del\ foton\ E_{\gamma'}(\theta):}$" + "\n"
        r"  $\frac{d E_{\gamma'}}{d\theta} = - \frac{E_\gamma \alpha \sin\theta}{[1 + \alpha(1 - \cos\theta)]^2} < 0 \quad \forall \theta \in (0, 180^\circ)$" + "\n"
        r"  Como la derivada es estrictamente negativa, $E_{\gamma'}(\theta)$ es estrictamente decreciente." + "\n"
        r"  $\Rightarrow$ $\mathbf{Minimo\ absoluto\ unico\ en\ \theta = 180^\circ}$ (retrodispersion): $E_{\gamma',\min} = \frac{E_\gamma}{1 + 2\alpha}$." + "\n\n"
        r"• $\mathbf{Derivada\ del\ electron\ E_e(\theta):}$" + "\n"
        r"  $\frac{d E_e}{d\theta} = - \frac{d E_{\gamma'}}{d\theta} = + \frac{E_\gamma \alpha \sin\theta}{[1 + \alpha(1 - \cos\theta)]^2} > 0 \quad \forall \theta \in (0, 180^\circ)$" + "\n"
        r"  Como la derivada es estrictamente positiva, $E_e(\theta)$ es estrictamente creciente." + "\n"
        r"  $\Rightarrow$ $\mathbf{Maximo\ absoluto\ unico\ en\ \theta = 180^\circ}$ (retrodispersion): $E_{e,\max} = \frac{2 E_\gamma^2}{E_0 + 2 E_\gamma}$." + "\n\n"
        r"$\mathbf{8.\ RESUMEN\ DE\ FORMULAS\ UTILIZADAS\ EN\ LA\ RESOLUCION:}$" + "\n\n"
        r"1. $\mathbf{Energia\ del\ electron\ en\ reposo:}\ E_0 = m_e c^2 = 511\ \mathrm{keV}$." + "\n"
        r"2. $\mathbf{Parametro\ adimensional:}\ \alpha = E_\gamma / E_0 = E_\gamma / 511\ \mathrm{keV}$." + "\n"
        r"3. $\mathbf{Consigna\ (a)\ -\ Foton\ dispersado:}\ E_{\gamma'}(\theta) = \frac{E_\gamma}{1 + \alpha(1 - \cos\theta)}$." + "\n"
        r"4. $\mathbf{Consigna\ (b)\ -\ Electron\ dispersado:}\ E_e(\theta) = E_\gamma - E_{\gamma'}(\theta) = \frac{E_\gamma^2(1 - \cos\theta)}{E_0 + E_\gamma(1 - \cos\theta)}$." + "\n"
        r"5. $\mathbf{Consigna\ (c)\ -\ Retrodispersion\ (\theta = 180^\circ):}$" + "\n"
        r"   $E_{\gamma'}(180^\circ) = \frac{E_\gamma}{1 + 2\alpha}, \qquad E_e(180^\circ) = \frac{2 E_\gamma^2}{E_0 + 2 E_\gamma} = E_\gamma \left[\frac{2\alpha}{1 + 2\alpha}\right]$." + "\n"
        r"6. $\mathbf{Consigna\ (d)\ -\ Angulo\ de\ extremos:}\ \mathbf{\theta = 180^\circ}$ (minimo de foton y maximo de electron)." + "\n"
        r"7. $\mathbf{Consigna\ (e)\ -\ Continuo\ Compton:}\ \mathrm{Intervalo}\ [0 \,,\, E_e(180^\circ)]$." + "\n"
        r"8. $\mathbf{Consigna\ (e)\ -\ Borde\ Compton\ (E_C):}\ \mathbf{E_C = E_e(180^\circ) = \frac{2 E_\gamma^2}{E_0 + 2 E_\gamma}}$."
    )
    ax2.text(0.08, 0.88, despeje_p2, fontsize=8.8, va='top', family='serif', linespacing=1.28)
    ax2.text(0.5, 0.03, "Página 2 / 2 — Fórmulas Finales Utilizadas", fontsize=8, ha='center', color='gray')
    pdf.savefig(fig2)
    plt.close(fig2)

print(f"[OK] Generado PDF de Despejes: {pdf_despejes}")

# -----------------------------------------------------------------------------
# 2. GENERAR: Resolucion_Efecto_Compton.pdf (solo consignas y graficos)
# -----------------------------------------------------------------------------
with PdfPages(pdf_resolucion) as pdf:
    # Pagina 1: Consigna a y b (graficos y tablas)
    fig1 = plt.figure(figsize=(8.5, 11), dpi=300)
    fig1.patch.set_facecolor('white')
    ax1 = fig1.add_axes([0, 0, 1, 1])
    ax1.axis('off')

    ax1.text(0.5, 0.955, "RESOLUCIÓN DE CONSIGNAS: EFECTO COMPTON", fontsize=15, weight='bold', ha='center', color='#1a365d')
    ax1.text(0.5, 0.935, "Autor: Adriel Levy  |  Carrera: Ingeniería Médica  |  Universidad Favaloro", fontsize=10, style='italic', ha='center', color='#2b6cb0')
    ax1.plot([0.08, 0.92], [0.92, 0.92], color='#2b6cb0', lw=1.2)

    # Consigna a texto y grafico
    ax1.text(0.08, 0.89, "CONSIGNA (a): Energía del Fotón Dispersado $E_{\\gamma'}(\\theta) = \\frac{E_\\gamma}{1 + \\alpha(1 - \\cos\\theta)}$", fontsize=10.5, weight='bold', color='#1a365d')
    img_a = mpimg.imread(os.path.join(base_dir, "grafico_a_fotones.png"))
    ax_a = fig1.add_axes([0.1, 0.52, 0.8, 0.35])
    ax_a.imshow(img_a)
    ax_a.axis('off')

    # Consigna b texto y grafico
    ax1.text(0.08, 0.48, "CONSIGNA (b): Energía Cinética del Electrón $E_e(\\theta) = E_\\gamma - E_{\\gamma'}(\\theta)$", fontsize=10.5, weight='bold', color='#1a365d')
    img_b = mpimg.imread(os.path.join(base_dir, "grafico_b_electrones.png"))
    ax_b = fig1.add_axes([0.1, 0.11, 0.8, 0.35])
    ax_b.imshow(img_b)
    ax_b.axis('off')

    ax1.text(0.5, 0.03, "Página 1 / 2 — Consignas (a) y (b)", fontsize=8, ha='center', color='gray')
    pdf.savefig(fig1)
    plt.close(fig1)

    # Pagina 2: Consignas c, d y e con espectros
    fig2 = plt.figure(figsize=(8.5, 11), dpi=300)
    fig2.patch.set_facecolor('white')
    ax2 = fig2.add_axes([0, 0, 1, 1])
    ax2.axis('off')

    ax2.text(0.5, 0.95, "CONSIGNAS (c), (d) y (e): RESULTADOS ESPECTRALES", fontsize=14, weight='bold', ha='center', color='#1a365d')
    ax2.plot([0.08, 0.92], [0.935, 0.935], color='#2b6cb0', lw=1.2)

    cde_text = (
        r"$\mathbf{CONSIGNA\ (c):\ Retrodispersion\ (\theta = 180^\circ,\ 1 - \cos 180^\circ = 2)}$" + "\n"
        r"• $\mathbf{140\ keV}:\ \alpha=0.2740 \ \Rightarrow\ E_{\gamma'}(180^\circ) = \mathbf{90.44\ keV}, \quad E_e(180^\circ) = \mathbf{49.56\ keV}$" + "\n"
        r"• $\mathbf{511\ keV}:\ \alpha=1.0000 \ \Rightarrow\ E_{\gamma'}(180^\circ) = \mathbf{170.33\ keV}, \quad E_e(180^\circ) = \mathbf{340.67\ keV}$" + "\n"
        r"• $\mathbf{662\ keV}:\ \alpha=1.2955 \ \Rightarrow\ E_{\gamma'}(180^\circ) = \mathbf{184.35\ keV}, \quad E_e(180^\circ) = \mathbf{477.65\ keV}$" + "\n"
        r"• $\mathbf{1000\ keV\ (1\ MeV)}:\ \alpha=1.9569 \ \Rightarrow\ E_{\gamma'}(180^\circ) = \mathbf{203.50\ keV}, \quad E_e(180^\circ) = \mathbf{796.50\ keV}$" + "\n\n"
        r"$\mathbf{CONSIGNA\ (d):\ Angulo\ de\ Minimo\ del\ Foton\ y\ Maximo\ del\ Electron}$" + "\n"
        r"Ocurre exclusivamente para el ángulo de retrodispersión: $\mathbf{\theta = 180^\circ\ (\pi\ \mathrm{rad})}$." + "\n"
        r"Fisicamente corresponde a un choque frontal elástico donde el fotón invierte su sentido." + "\n\n"
        r"$\mathbf{CONSIGNA\ (e):\ Continuo\ Compton\ y\ Borde\ Compton\ (E_C = E_e(180^\circ))}$" + "\n"
        r"• $\mathbf{140\ keV}:$ Continuo en $[\mathbf{0.00,\ 49.56}]\ \mathrm{keV}$, Borde Compton en $\mathbf{E_C = 49.56\ keV}$." + "\n"
        r"• $\mathbf{511\ keV}:$ Continuo en $[\mathbf{0.00,\ 340.67}]\ \mathrm{keV}$, Borde Compton en $\mathbf{E_C = 340.67\ keV}$." + "\n"
        r"• $\mathbf{662\ keV}:$ Continuo en $[\mathbf{0.00,\ 477.65}]\ \mathrm{keV}$, Borde Compton en $\mathbf{E_C = 477.65\ keV}$." + "\n"
        r"• $\mathbf{1000\ keV}:$ Continuo en $[\mathbf{0.00,\ 796.50}]\ \mathrm{keV}$, Borde Compton en $\mathbf{E_C = 796.50\ keV}$."
    )
    ax2.text(0.08, 0.92, cde_text, fontsize=8.8, va='top', family='serif', linespacing=1.25)

    img_e = mpimg.imread(os.path.join(base_dir, "grafico_e_espectros_continuo.png"))
    ax_e = fig2.add_axes([0.1, 0.08, 0.8, 0.38])
    ax_e.imshow(img_e)
    ax_e.axis('off')

    ax2.text(0.5, 0.03, "Página 2 / 2 — Consignas (c), (d) y (e) con Espectros Compton", fontsize=8, ha='center', color='gray')
    pdf.savefig(fig2)
    plt.close(fig2)

print(f"[OK] Generado PDF de Resolución: {pdf_resolucion}")
