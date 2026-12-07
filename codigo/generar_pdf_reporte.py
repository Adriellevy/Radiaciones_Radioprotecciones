r"""
Generador de documento PDF para la resolucion del Efecto Compton
Crea 'Resolucion_Efecto_Compton.pdf' en la carpeta R&R
utilizando matplotlib.backends.backend_pdf con formulas matematicas, tablas y graficos integrados.
"""

import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.image as mpimg

# Directorios
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf_path = os.path.join(base_dir, "Resolucion_Efecto_Compton.pdf")
graficos_dir = os.path.join(base_dir, "codigo", "graficos")

with PdfPages(pdf_path) as pdf:
    # -------------------------------------------------------------------------
    # PAGINA 1: PORTADA Y DEDUCCION TEORICA (PASO A PASO)
    # -------------------------------------------------------------------------
    fig = plt.figure(figsize=(8.5, 11), dpi=300)
    fig.patch.set_facecolor('white')
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis('off')

    # Encabezado
    ax.text(0.5, 0.94, "EFECTO COMPTON EN CRISTAL DE CENTELLEO", fontsize=15, weight='bold', ha='center', color='#1a365d')
    ax.text(0.5, 0.915, "Resolución Completa, Despejes Paso a Paso y Análisis Espectral", fontsize=11, style='italic', ha='center', color='#2b6cb0')
    ax.plot([0.08, 0.92], [0.90, 0.90], color='#2b6cb0', lw=1.5)

    # Marco Teórico y Enunciado
    intro_text = (
        "Consigna: Radiación gamma incide en un cristal detector de centelleo con energías incidentes:\n"
        "140 keV,  511 keV,  662 keV  y  1 MeV (1000 keV). Interacción Compton con escape del fotón.\n\n"
        "1. DEDUCCIÓN RELATIVISTA Y DESPEJE PASO A PASO:\n"
        "• Fotón incidente: E_gamma, momento p_gamma = E_gamma / c.\n"
        "• Electrón en reposo en el cristal: E_0 = m_e c^2 = 511 keV,  p_e = 0.\n"
        "• Fotón dispersado: E_gamma', momento p_gamma' = E_gamma' / c (ángulo theta).\n"
        "• Electrón de retroceso: E_{e,tot} = E_e + m_e c^2, momento p_e' (energía cinética E_e)."
    )
    ax.text(0.08, 0.885, intro_text, fontsize=9.2, va='top', family='sans-serif', linespacing=1.35)

    # Pasos de despeje matematico con simbolos compatibles de mathtext
    algebra_text = (
        r"$\mathbf{Paso\ 1:\ Conservacion\ de\ Energia}$" + "\n"
        r"$E_\gamma + m_e c^2 = E_{\gamma'} + E_{e,\mathrm{tot}} \quad \Rightarrow \quad E_{e,\mathrm{tot}} = (E_\gamma - E_{\gamma'}) + m_e c^2, \quad E_e = E_\gamma - E_{\gamma'}$" + "\n\n"
        r"$\mathbf{Paso\ 2:\ Conservacion\ de\ Momento\ Lineal}$" + "\n"
        r"$\vec{p}_\gamma = \vec{p}_{\gamma'} + \vec{p}_e' \quad \Rightarrow \quad \vec{p}_e' = \vec{p}_\gamma - \vec{p}_{\gamma'}$" + "\n"
        r"$|\vec{p}_e'|^2 = |\vec{p}_\gamma|^2 + |\vec{p}_{\gamma'}|^2 - 2 (\vec{p}_\gamma \cdot \vec{p}_{\gamma'}) = p_\gamma^2 + p_{\gamma'}^2 - 2 p_\gamma p_{\gamma'} \cos\theta$" + "\n"
        r"$\Rightarrow (p_e' c)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta \quad \mathrm{(Ecuacion\ 1)}$" + "\n\n"
        r"$\mathbf{Paso\ 3:\ Relacion\ Relativista\ del\ Electron}$" + "\n"
        r"$E_{e,\mathrm{tot}}^2 = (p_e' c)^2 + (m_e c^2)^2 \quad \Rightarrow \quad (p_e' c)^2 = E_{e,\mathrm{tot}}^2 - (m_e c^2)^2 \quad \mathrm{(Ecuacion\ 2)}$" + "\n\n"
        r"$\mathbf{Paso\ 4:\ Igualacion\ e\ Integracion\ Algebraica}$" + "\n"
        r"$[(E_\gamma - E_{\gamma'}) + m_e c^2]^2 - (m_e c^2)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$" + "\n"
        r"$(E_\gamma - E_{\gamma'})^2 + 2(E_\gamma - E_{\gamma'})(m_e c^2) + (m_e c^2)^2 - (m_e c^2)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$" + "\n"
        r"$E_\gamma^2 - 2 E_\gamma E_{\gamma'} + E_{\gamma'}^2 + 2(E_\gamma - E_{\gamma'})(m_e c^2) = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$" + "\n"
        r"$-2 E_\gamma E_{\gamma'} + 2(E_\gamma - E_{\gamma'})(m_e c^2) = -2 E_\gamma E_{\gamma'} \cos\theta$" + "\n"
        r"$(E_\gamma - E_{\gamma'})(m_e c^2) = E_\gamma E_{\gamma'}(1 - \cos\theta)$" + "\n"
        r"$\frac{E_\gamma - E_{\gamma'}}{E_\gamma E_{\gamma'}} = \frac{1 - \cos\theta}{m_e c^2} \quad \Rightarrow \quad \frac{1}{E_{\gamma'}} - \frac{1}{E_\gamma} = \frac{1 - \cos\theta}{E_0}$" + "\n"
        r"$\frac{1}{E_{\gamma'}} = \frac{E_0 + E_\gamma(1 - \cos\theta)}{E_\gamma E_0} \quad \Rightarrow \quad \mathbf{E_{\gamma'}(\theta) = \frac{E_\gamma}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} = \frac{E_\gamma}{1 + \alpha(1 - \cos\theta)}}$" + "\n\n"
        r"$\mathbf{Paso\ 5:\ Despeje\ de\ la\ Energia\ Cinetica\ del\ Electron\ E_e(\theta)}$" + "\n"
        r"$E_e(\theta) = E_\gamma - E_{\gamma'}(\theta) = E_\gamma \left[1 - \frac{1}{1 + \alpha(1 - \cos\theta)}\right] = \mathbf{E_\gamma \left[\frac{\alpha(1 - \cos\theta)}{1 + \alpha(1 - \cos\theta)}\right] = \frac{E_\gamma^2(1 - \cos\theta)}{E_0 + E_\gamma(1 - \cos\theta)}}$"
    )
    ax.text(0.08, 0.69, algebra_text, fontsize=8.6, va='top', family='serif', linespacing=1.28)

    ax.text(0.5, 0.03, "Página 1 / 3 — Documento generado en formato LaTeX / PDF", fontsize=8, ha='center', color='gray')
    pdf.savefig(fig)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # PAGINA 2: CONSIGNA (a) y (b) - GRAFICOS Y TABLAS
    # -------------------------------------------------------------------------
    fig2 = plt.figure(figsize=(8.5, 11), dpi=300)
    fig2.patch.set_facecolor('white')
    ax2 = fig2.add_axes([0, 0, 1, 1])
    ax2.axis('off')

    ax2.text(0.5, 0.95, "CONSIGNAS (a) y (b): GRÁFICAS DE ENERGÍA vs. ÁNGULO", fontsize=14, weight='bold', ha='center', color='#1a365d')
    ax2.plot([0.08, 0.92], [0.935, 0.935], color='#2b6cb0', lw=1.2)

    # Incrustar gráfico A
    img_a = mpimg.imread(os.path.join(graficos_dir, "grafico_a_fotones.png"))
    ax_img_a = fig2.add_axes([0.1, 0.54, 0.8, 0.38])
    ax_img_a.imshow(img_a)
    ax_img_a.axis('off')

    # Incrustar gráfico B
    img_b = mpimg.imread(os.path.join(graficos_dir, "grafico_b_electrones.png"))
    ax_img_b = fig2.add_axes([0.1, 0.12, 0.8, 0.38])
    ax_img_b.imshow(img_b)
    ax_img_b.axis('off')

    ax2.text(0.5, 0.03, "Página 2 / 3 — Curvas angulares de dispersión Compton", fontsize=8, ha='center', color='gray')
    pdf.savefig(fig2)
    plt.close(fig2)

    # -------------------------------------------------------------------------
    # PAGINA 3: CONSIGNA (c), (d) y (e) - RETRODISPERSION, EXTREMOS Y ESPECTRO
    # -------------------------------------------------------------------------
    fig3 = plt.figure(figsize=(8.5, 11), dpi=300)
    fig3.patch.set_facecolor('white')
    ax3 = fig3.add_axes([0, 0, 1, 1])
    ax3.axis('off')

    ax3.text(0.5, 0.95, "CONSIGNAS (c), (d) y (e): RETRODISPERSIÓN Y ESPECTRO GAMMA", fontsize=13, weight='bold', ha='center', color='#1a365d')
    ax3.plot([0.08, 0.92], [0.935, 0.935], color='#2b6cb0', lw=1.2)

    c_text = (
        r"$\mathbf{CONSIGNA\ (c):\ Retrodispersion\ (\theta = 180^\circ,\ \cos 180^\circ = -1,\ 1 - \cos 180^\circ = 2)}$" + "\n"
        r"$E_{\gamma'}(180^\circ) = \frac{E_\gamma}{1 + 2\alpha}, \qquad E_e(180^\circ) = \frac{2 E_\gamma^2}{E_0 + 2 E_\gamma} = E_\gamma \left(\frac{2\alpha}{1 + 2\alpha}\right)$" + "\n"
        r"• $\mathbf{140\ keV}:\ \alpha=0.2740 \ \Rightarrow\ E_{\gamma'}(180^\circ) = \mathbf{90.44\ keV}, \quad E_e(180^\circ) = \mathbf{49.56\ keV}$" + "\n"
        r"• $\mathbf{511\ keV}:\ \alpha=1.0000 \ \Rightarrow\ E_{\gamma'}(180^\circ) = \mathbf{170.33\ keV}, \quad E_e(180^\circ) = \mathbf{340.67\ keV}$" + "\n"
        r"• $\mathbf{662\ keV}:\ \alpha=1.2955 \ \Rightarrow\ E_{\gamma'}(180^\circ) = \mathbf{184.35\ keV}, \quad E_e(180^\circ) = \mathbf{477.65\ keV}$" + "\n"
        r"• $\mathbf{1000\ keV\ (1\ MeV)}:\ \alpha=1.9569 \ \Rightarrow\ E_{\gamma'}(180^\circ) = \mathbf{203.50\ keV}, \quad E_e(180^\circ) = \mathbf{796.50\ keV}$" + "\n\n"
        r"$\mathbf{CONSIGNA\ (d):\ Demostracion\ de\ Minimo\ y\ Maximo}$" + "\n"
        r"$\frac{d E_{\gamma'}}{d\theta} = -\frac{E_\gamma \alpha \sin\theta}{[1 + \alpha(1 - \cos\theta)]^2} < 0\quad \forall\theta \in (0, 180^\circ) \ \Rightarrow\ \text{Funcion estrictamente decreciente. Minimo en }\mathbf{\theta = 180^\circ}$" + "\n"
        r"$\frac{d E_e}{d\theta} = +\frac{E_\gamma \alpha \sin\theta}{[1 + \alpha(1 - \cos\theta)]^2} > 0\quad \forall\theta \in (0, 180^\circ) \ \Rightarrow\ \text{Funcion estrictamente creciente. Maximo en }\mathbf{\theta = 180^\circ}$" + "\n\n"
        r"$\mathbf{CONSIGNA\ (e):\ Continuo\ Compton\ y\ Borde\ Compton\ (E_C = E_{e,\max} = E_e(180^\circ))}$" + "\n"
        r"• $\mathbf{140\ keV}:$ Continuo en $[\mathbf{0.00,\ 49.56}]\ \mathrm{keV}$, Borde Compton en $\mathbf{E_C = 49.56\ keV}$." + "\n"
        r"• $\mathbf{511\ keV}:$ Continuo en $[\mathbf{0.00,\ 340.67}]\ \mathrm{keV}$, Borde Compton en $\mathbf{E_C = 340.67\ keV}$." + "\n"
        r"• $\mathbf{662\ keV}:$ Continuo en $[\mathbf{0.00,\ 477.65}]\ \mathrm{keV}$, Borde Compton en $\mathbf{E_C = 477.65\ keV}$." + "\n"
        r"• $\mathbf{1000\ keV}:$ Continuo en $[\mathbf{0.00,\ 796.50}]\ \mathrm{keV}$, Borde Compton en $\mathbf{E_C = 796.50\ keV}$."
    )
    ax3.text(0.08, 0.92, c_text, fontsize=8.8, va='top', family='serif', linespacing=1.28)

    # Incrustar grafico de espectros
    img_e = mpimg.imread(os.path.join(graficos_dir, "grafico_e_espectros_continuo.png"))
    ax_img_e = fig3.add_axes([0.1, 0.08, 0.8, 0.36])
    ax_img_e.imshow(img_e)
    ax_img_e.axis('off')

    ax3.text(0.5, 0.03, "Página 3 / 3 — Análisis espectral y borde Compton", fontsize=8, ha='center', color='gray')
    pdf.savefig(fig3)
    plt.close(fig3)

print(f"[OK] Reporte PDF generado exitosamente en: {pdf_path}")
