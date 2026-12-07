# Resolución de Consignas: Efecto Compton en Cristal de Centelleo

**Autor:** Adriel Levy  
**Carrera:** Ingeniería Biomédica  
**Institución:** Universidad Favaloro  
---

## Parámetros del Problema
- **Energías incidentes:** 140 keV, 511 keV, 662 keV y 1000 keV (1 MeV).
- **Energía en reposo del electrón:** E_0 = m_e · c² = 511 keV.
- **Condición:** Interacción por Efecto Compton en el cristal con **escape del fotón dispersado**. La energía absorbida y medida es únicamente la energía cinética E_e del electrón de retroceso.

---

## Consigna a) Energía del Fotón Dispersado E_γ'(θ)

La energía del fotón dispersado en función del ángulo de deflexión θ es:

$E_{\gamma'}(\theta) = \frac{E_\gamma}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} = \frac{E_\gamma}{1 + \alpha(1 - \cos\theta)}$

donde **α = E_γ / E_0** (con E_0 = 511 keV).

### Tabla de Valores Angulares (E_γ' en keV)

| Ángulo θ | cos(θ) | 1 - cos(θ) | E_γ = 140 keV | E_γ = 511 keV | E_γ = 662 keV | E_γ = 1000 keV |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0° | 1.0000 | 0.0000 | 140.00 | 511.00 | 662.00 | 1000.00 |
| 30° | 0.8660 | 0.1340 | 135.04 | 450.63 | 564.09 | 792.28 |
| 45° | 0.7071 | 0.2929 | 129.60 | 395.24 | 479.90 | 635.66 |
| 60° | 0.5000 | 0.5000 | 123.13 | 340.67 | 401.76 | 505.44 |
| 90° | 0.0000 | 1.0000 | 109.89 | 255.50 | 288.39 | 338.19 |
| 120° | -0.5000 | 1.5000 | 99.22 | 204.40 | 224.92 | 254.10 |
| 135° | -0.7071 | 1.7071 | 95.39 | 188.76 | 206.13 | 230.38 |
| **180°** | **-1.0000** | **2.0000** | **90.44** | **170.33** | **184.35** | **203.50** |

### Gráfico Consigna a)
![Fotón dispersado en función del ángulo](grafico_a_fotones.png)

---

## Consigna b) Energía Cinética del Electrón Dispersado E_e(θ)

La energía cinética transferida al electrón de retroceso en el cristal es:

$E_e(\theta) = E_\gamma - E_{\gamma'}(\theta) = \frac{E_\gamma^2 (1 - \cos\theta)}{E_0 + E_\gamma(1 - \cos\theta)} = E_\gamma \left[\frac{\alpha(1 - \cos\theta)}{1 + \alpha(1 - \cos\theta)}\right]$

### Tabla de Valores Angulares (E_e en keV)

| Ángulo θ | cos(θ) | 1 - cos(θ) | E_γ = 140 keV | E_γ = 511 keV | E_γ = 662 keV | E_γ = 1000 keV |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0° | 1.0000 | 0.0000 | 0.00 | 0.00 | 0.00 | 0.00 |
| 30° | 0.8660 | 0.1340 | 4.96 | 60.37 | 97.91 | 207.72 |
| 45° | 0.7071 | 0.2929 | 10.40 | 115.76 | 182.10 | 364.34 |
| 60° | 0.5000 | 0.5000 | 16.87 | 170.33 | 260.24 | 494.56 |
| 90° | 0.0000 | 1.0000 | 30.11 | 255.50 | 373.61 | 661.81 |
| 120° | -0.5000 | 1.5000 | 40.78 | 306.60 | 437.08 | 745.90 |
| 135° | -0.7071 | 1.7071 | 44.61 | 322.24 | 455.87 | 769.62 |
| **180°** | **-1.0000** | **2.0000** | **49.56** | **340.67** | **477.65** | **796.50** |

### Gráfico Consigna b)
![Electrón dispersado en función del ángulo](grafico_b_electrones.png)

---

## Consigna c) Caso de Retrodispersión (θ = 180°)

En retrodispersión: θ = 180°, por lo que cos(180°) = -1 y (1 - cos 180°) = 2:

$E_{\gamma'}(180^\circ) = \frac{E_\gamma}{1 + \frac{2 E_\gamma}{E_0}} = \frac{E_\gamma}{1 + 2\alpha}$

$E_e(180^\circ) = \frac{2 E_\gamma^2}{E_0 + 2 E_\gamma} = E_\gamma \left[\frac{2\alpha}{1 + 2\alpha}\right]$

### Cálculos Numéricos por Energía (E_0 = 511 keV):

1. **Para E_γ = 140 keV:**
   - α = 140 / 511 ≈ 0.2740  ==>  1 + 2α = 1.5479
   - Fotón dispersado: **E_γ'(180°) = 140 / 1.5479 = 90.44 keV**
   - Electrón dispersado: **E_e(180°) = 140 - 90.44 = 49.56 keV**

2. **Para E_γ = 511 keV:**
   - α = 511 / 511 = 1.0000  ==>  1 + 2α = 3.0000
   - Fotón dispersado: **E_γ'(180°) = 511 / 3 = 170.33 keV**
   - Electrón dispersado: **E_e(180°) = 511 - 170.33 = 340.67 keV**

3. **Para E_γ = 662 keV:**
   - α = 662 / 511 ≈ 1.2955  ==>  1 + 2α = 3.5910
   - Fotón dispersado: **E_γ'(180°) = 662 / 3.5910 = 184.35 keV**
   - Electrón dispersado: **E_e(180°) = 662 - 184.35 = 477.65 keV**

4. **Para E_γ = 1000 keV (1 MeV):**
   - α = 1000 / 511 ≈ 1.9569  ==>  1 + 2α = 4.9139
   - Fotón dispersado: **E_γ'(180°) = 1000 / 4.9139 = 203.50 keV (0.2035 MeV)**
   - Electrón dispersado: **E_e(180°) = 1000 - 203.50 = 796.50 keV (0.7965 MeV)**

---

## Consigna d) Ángulo de Mínima Energía del Fotón y Máxima del Electrón

> **Respuesta:**
> El fotón dispersado tiene **mínima energía** y el electrón dispersado tiene **máxima energía cinética** para el ángulo único de:
> **θ = 180° (π radianes) — Caso de Retrodispersión**

**Justificación con Ecuaciones:**

1. **Análisis por denominador máximo:**
   En la expresión de la energía del fotón dispersado:
   
   $E_{\gamma'}(\theta) = \frac{E_\gamma}{1 + \alpha(1 - \cos\theta)}$
   
   Para que $E_{\gamma'}$ sea **mínimo**, el denominador $[1 + \alpha(1 - \cos\theta)]$ debe ser **máximo**. Como el rango de la función coseno es $-1 \le \cos\theta \le 1$, el valor máximo del término $(1 - \cos\theta)$ es $2$, el cual ocurre cuando:
   
   $\cos\theta = -1 \implies \theta = 180^\circ$

2. **Análisis de la energía del electrón:**
   Como $E_e(\theta) = E_\gamma - E_{\gamma'}(\theta)$:
   
   $E_e(\theta) = E_\gamma \left[\frac{\alpha(1 - \cos\theta)}{1 + \alpha(1 - \cos\theta)}\right]$
   
   La energía cinética $E_e$ es **máxima** cuando $E_{\gamma'}$ es mínimo, es decir, cuando $(1 - \cos\theta) = 2 \implies \theta = 180^\circ$:
   
   $E_{e,\text{máx}} = E_e(180^\circ) = \frac{2 E_\gamma^2}{E_0 + 2 E_\gamma}$

3. **Demostración mediante derivadas:**
   
   $\frac{d E_{\gamma'}}{d\theta} = - \frac{E_\gamma \alpha \sin\theta}{[1 + \alpha(1 - \cos\theta)]^2} < 0 \quad \text{para todo } \theta \in (0^\circ, 180^\circ)$
   
   $\frac{d E_e}{d\theta} = + \frac{E_\gamma \alpha \sin\theta}{[1 + \alpha(1 - \cos\theta)]^2} > 0 \quad \text{para todo } \theta \in (0^\circ, 180^\circ)$
   
   Al ser la derivada de $E_{\gamma'}$ estrictamente negativa (función decreciente) y la de $E_e$ estrictamente positiva (función creciente) en todo el intervalo $(0^\circ, 180^\circ)$, el mínimo de $E_{\gamma'}$ y el máximo de $E_e$ se ubican de forma única en el extremo superior **θ = 180°**.

**Justificación Física:**
Corresponde a una **colisión frontal elástica** (*head-on collision*). El fotón incidente invierte completamente su sentido de avance (rebote a 180°), sufriendo la máxima variación posible de su momento lineal. Por conservación de momento y energía, en esta colisión frontal se transfiere al electrón la máxima energía cinética física y cinemáticamente posible.

---

## Consigna e) Continuo Compton y Borde Compton

Bajo la condición de escape del fotón dispersado, la única energía absorbida en el cristal es la energía cinética del electrón E_e(θ).
- Como el ángulo θ puede tomar cualquier valor entre 0° y 180°, la energía depositada cubre de forma continua el intervalo **[0 , E_e(180°)]**, denominado **Continuo Compton**.
- La energía máxima transferible es E_e(180°), lo que genera una caída abrupta en el número de cuentas del espectro: el **Borde Compton (E_C)**.

### Resumen Espectral por Energía:

| Energía Incidente (E_γ) | Extensión del Continuo Compton | Ubicación del Borde Compton (E_C) | Energía del Fotón que Escapa |
|:---:|:---:|:---:|:---:|
| **140 keV** | [0.00 , 49.56] keV | **49.56 keV** | 90.44 keV |
| **511 keV** | [0.00 , 340.67] keV | **340.67 keV** | 170.33 keV |
| **662 keV** | [0.00 , 477.65] keV | **477.65 keV** | 184.35 keV |
| **1000 keV (1 MeV)** | [0.00 , 796.50] keV | **796.50 keV** (0.7965 MeV) | 203.50 keV (0.2035 MeV) |

### Gráfico Consigna e)
![Continuo y Borde Compton en Cristal de Centelleo](grafico_e_espectros_continuo.png)
