# Deducción Matemática y Despejes Paso a Paso: Efecto Compton

**Autor:** Adriel Levy  
**Carrera:** Ingeniería Biomédica  
**Institución:** Universidad Favaloro  

---

Este documento contiene el desarrollo algebraico formal y relativista del **Efecto Compton**. Se parte de los primeros principios (conservación de energía y momento lineal cuadridimensional), detallando cada paso intermedio, simplificación y cancelación, culminando en un cuadro claro de las fórmulas operativas utilizadas.

---

## 1. Definición de Variables y Sistema Físico

Se modela la colisión elástica entre un fotón gamma monoenergético y un electrón atómico libre y estacionario en el cristal:
- **E_γ = h·ν:** Energía del fotón incidente.
- **p_γ:** Momento lineal del fotón incidente, con magnitud p_γ = E_γ / c.
- **E_0 = m_e · c² = 511 keV:** Energía en reposo del electrón (m_e masa del electrón, c velocidad de la luz).
- **p_e = 0:** Momento inicial del electrón en reposo.
- **E_γ' = h·ν':** Energía del fotón dispersado.
- **p_γ':** Momento lineal del fotón dispersado, con magnitud p_γ' = E_γ' / c.
- **θ:** Ángulo de dispersión del fotón respecto al eje de incidencia original.
- **E_{e,tot} = E_e + m_e · c²:** Energía relativista total del electrón tras la colisión.
- **E_e:** Energía cinética impartida al electrón de retroceso.
- **p_e':** Momento lineal del electrón de retroceso.

---

## 2. Desarrollo Relativista y Despejes Paso a Paso

### Paso 1: Ley de Conservación de la Energía Total
La energía total del sistema aislado antes de la colisión es igual a la energía total después de la misma:

$$E_\gamma + m_e c^2 = E_{\gamma'} + E_{e,\text{tot}}$$

Despejando la energía total del electrón:

$$E_{e,\text{tot}} = (E_\gamma - E_{\gamma'}) + m_e c^2 \quad \text{--- [Ecuación 1]}$$

Por definición de energía cinética relativista ($E_e = E_{e,\text{tot}} - m_e c^2$):

$$E_e = E_\gamma - E_{\gamma'} \quad \text{--- [Ecuación 2]}$$

---

### Paso 2: Ley de Conservación del Momento Lineal
El momento lineal total se conserva vectorialmente:

$$\vec{p}_\gamma = \vec{p}_{\gamma'} + \vec{p}_e' \implies \vec{p}_e' = \vec{p}_\gamma - \vec{p}_{\gamma'}$$

Efectuamos el producto escalar del vector por sí mismo para obtener el cuadrado de su magnitud:

$$|\vec{p}_e'|^2 = (\vec{p}_\gamma - \vec{p}_{\gamma'}) \cdot (\vec{p}_\gamma - \vec{p}_{\gamma'}) = |\vec{p}_\gamma|^2 + |\vec{p}_{\gamma'}|^2 - 2 (\vec{p}_\gamma \cdot \vec{p}_{\gamma'})$$

Sabiendo que el producto escalar es $p_\gamma p_{\gamma'} \cos\theta$:

$$p_e'^2 = p_\gamma^2 + p_{\gamma'}^2 - 2 p_\gamma p_{\gamma'} \cos\theta$$

Multiplicamos toda la ecuación por c²:

$$(p_e' c)^2 = (p_\gamma c)^2 + (p_{\gamma'} c)^2 - 2 (p_\gamma c)(p_{\gamma'} c) \cos\theta$$

Sustituyendo p_γ · c = E_γ y p_γ' · c = E_γ':

$$(p_e' c)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta \quad \text{--- [Ecuación 3]}$$

---

### Paso 3: Relación Invariante Relativista para el Electrón
La relación relativista general que vincula energía total, momento y masa en reposo de cualquier partícula con masa es:

$$E_{e,\text{tot}}^2 = (p_e' c)^2 + (m_e c^2)^2 \implies (p_e' c)^2 = E_{e,\text{tot}}^2 - (m_e c^2)^2 \quad \text{--- [Ecuación 4]}$$

---

### Paso 4: Igualación y Despeje Algebraico Detallado de E_γ'(θ)
Igualamos la **[Ecuación 4]** con la **[Ecuación 3]**:

$$E_{e,\text{tot}}^2 - (m_e c^2)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$$

Sustituimos $E_{e,\text{tot}} = (E_\gamma - E_{\gamma'}) + m_e c^2$ de la [Ecuación 1]:

$$\left[(E_\gamma - E_{\gamma'}) + m_e c^2\right]^2 - (m_e c^2)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$$

Desarrollamos el binomio al cuadrado:

$$(E_\gamma - E_{\gamma'})^2 + 2(E_\gamma - E_{\gamma'})(m_e c^2) + (m_e c^2)^2 - (m_e c^2)^2 = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$$

Cancelamos los términos opuestos $(m_e c^2)^2 - (m_e c^2)^2 = 0$:

$$(E_\gamma - E_{\gamma'})^2 + 2(E_\gamma - E_{\gamma'})(m_e c^2) = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$$

Expandimos el término $(E_\gamma - E_{\gamma'})^2 = E_\gamma^2 - 2 E_\gamma E_{\gamma'} + E_{\gamma'}^2$:

$$E_\gamma^2 - 2 E_\gamma E_{\gamma'} + E_{\gamma'}^2 + 2(E_\gamma - E_{\gamma'})(m_e c^2) = E_\gamma^2 + E_{\gamma'}^2 - 2 E_\gamma E_{\gamma'} \cos\theta$$

Restamos $E_\gamma^2 + E_{\gamma'}^2$ en ambos lados:

$$-2 E_\gamma E_{\gamma'} + 2(E_\gamma - E_{\gamma'})(m_e c^2) = -2 E_\gamma E_{\gamma'} \cos\theta$$

Dividimos toda la ecuación entre 2:

$$-E_\gamma E_{\gamma'} + (E_\gamma - E_{\gamma'})(m_e c^2) = -E_\gamma E_{\gamma'} \cos\theta$$

Sumamos E_γ · E_γ' a ambos miembros:

$$(E_\gamma - E_{\gamma'})(m_e c^2) = E_\gamma E_{\gamma'} - E_\gamma E_{\gamma'} \cos\theta$$

Factorizamos el producto E_γ · E_γ' en el miembro derecho:

$$(E_\gamma - E_{\gamma'})(m_e c^2) = E_\gamma E_{\gamma'} (1 - \cos\theta)$$

Dividimos ambos miembros por $E_\gamma E_{\gamma'} (m_e c^2)$:

$$\frac{E_\gamma - E_{\gamma'}}{E_\gamma E_{\gamma'}} = \frac{1 - \cos\theta}{m_e c^2}$$

Descomponemos la fracción izquierda:

$$\frac{E_\gamma}{E_\gamma E_{\gamma'}} - \frac{E_{\gamma'}}{E_\gamma E_{\gamma'}} = \frac{1 - \cos\theta}{m_e c^2} \implies \frac{1}{E_{\gamma'}} - \frac{1}{E_\gamma} = \frac{1 - \cos\theta}{m_e c^2}$$

Definiendo la energía en reposo del electrón $E_0 \equiv m_e c^2 = 511\text{ keV}$:

$$\frac{1}{E_{\gamma'}} = \frac{1}{E_\gamma} + \frac{1 - \cos\theta}{E_0}$$

Buscamos común denominador:

$$\frac{1}{E_{\gamma'}} = \frac{E_0 + E_\gamma(1 - \cos\theta)}{E_\gamma E_0}$$

Invirtiendo ambos miembros:

$$E_{\gamma'}(\theta) = \frac{E_\gamma E_0}{E_0 + E_\gamma(1 - \cos\theta)}$$

Dividiendo numerador y denominador entre E_0:

$$E_{\gamma'}(\theta) = \frac{E_\gamma}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} = \frac{E_\gamma}{1 + \alpha(1 - \cos\theta)}$$

donde **α = E_γ / E_0**.

---

### Paso 5: Despeje de la Energía Cinética del Electrón E_e(θ)
A partir de $E_e(\theta) = E_\gamma - E_{\gamma'}(\theta)$:

$$E_e(\theta) = E_\gamma - \frac{E_\gamma}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} = E_\gamma \left[ 1 - \frac{1}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} \right]$$

Efectuando la resta dentro del corchete:

$$1 - \frac{1}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} = \frac{\left[1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)\right] - 1}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} = \frac{\frac{E_\gamma}{E_0}(1 - \cos\theta)}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)}$$

Por lo tanto:

$$E_e(\theta) = E_\gamma \left[ \frac{\frac{E_\gamma}{E_0}(1 - \cos\theta)}{1 + \frac{E_\gamma}{E_0}(1 - \cos\theta)} \right] = \frac{E_\gamma^2 (1 - \cos\theta)}{E_0 + E_\gamma(1 - \cos\theta)} = E_\gamma \left[ \frac{\alpha(1 - \cos\theta)}{1 + \alpha(1 - \cos\theta)} \right]$$

---

### Paso 6: Demostración Analítica de Extremos Mediante Derivadas
Analizamos el comportamiento de las funciones en el dominio angular físico θ ∈ [0, π]:

1. **Derivada de la energía del fotón dispersado E_γ'(θ):**

   $$\frac{d E_{\gamma'}}{d\theta} = \frac{d}{d\theta}\left( \frac{E_\gamma}{1 + \alpha(1 - \cos\theta)} \right) = - \frac{E_\gamma \cdot \alpha \sin\theta}{\left[1 + \alpha(1 - \cos\theta)\right]^2}$$

   - En el interior del intervalo θ ∈ (0, π), se tiene sen(θ) > 0.
   - Dado que E_γ > 0, α > 0 y el denominador al cuadrado es estrictamente positivo:
     dE_γ'/dθ < 0 para todo θ ∈ (0, π).
   - Esto demuestra formalmente que E_γ'(θ) es una **función estrictamente decreciente** en todo su dominio.
   - **Máximo absoluto en θ = 0°:** E_γ',máx = E_γ.
   - **Mínimo absoluto en θ = 180° (retrodispersión):**

     $$E_{\gamma',\min} = \frac{E_\gamma}{1 + 2\alpha}$$

2. **Derivada de la energía cinética del electrón E_e(θ):**

   $$\frac{d E_e}{d\theta} = \frac{d}{d\theta}(E_\gamma - E_{\gamma'}) = - \frac{d E_{\gamma'}}{d\theta} = \frac{E_\gamma \alpha \sin\theta}{\left[1 + \alpha(1 - \cos\theta)\right]^2} > 0$$

   - Dado que la derivada es estrictamente positiva para todo θ ∈ (0, π), E_e(θ) es una **función estrictamente creciente** en todo su dominio.
   - **Mínimo absoluto en θ = 0°:** E_e,mín = 0.
   - **Máximo absoluto en θ = 180° (retrodispersión):**

     $$E_{e,\max} = \frac{2 E_\gamma^2}{E_0 + 2 E_\gamma} = E_\gamma \left( \frac{2\alpha}{1 + 2\alpha} \right)$$

---

## 3. Resumen Final: Fórmulas Utilizadas en la Resolución

A continuación se sintetizan de forma clara las fórmulas empleadas para resolver cada consigna del problema:

| Concepto / Consigna | Fórmula Operativa | Variables y Constantes |
| :--- | :--- | :--- |
| **Constante fundamental** | E_0 = m_e · c² = 511 keV | Energía del electrón en reposo |
| **Parámetro adimensional** | α = E_γ / E_0 = E_γ / 511 keV | Razón de energía incidente |
| **Consigna (a): Fotón dispersado** | E_γ'(θ) = E_γ / [1 + α · (1 - cos θ)] | θ entre 0° y 180° |
| **Consigna (b): Electrón dispersado** | E_e(θ) = E_γ - E_γ'(θ) = [E_γ² · (1 - cos θ)] / [E_0 + E_γ · (1 - cos θ)] | Energía cinética transferida |
| **Consigna (c): Fotón en retrodispersión** | E_γ'(180°) = E_γ / (1 + 2α) | cos(180°) = -1  ==>  1 - cos(180°) = 2 |
| **Consigna (c): Electrón en retrodispersión** | E_e(180°) = (2 E_γ²) / (E_0 + 2 E_γ) = E_γ · [2α / (1 + 2α)] | Máxima energía cinética |
| **Consigna (d): Ángulo de extremos** | θ = 180° (π radianes) | Mínimo de E_γ' y Máximo de E_e |
| **Consigna (e): Continuo Compton** | Intervalo [0 , E_e(180°)] | Espectro de energía absorbida |
| **Consigna (e): Borde Compton (E_C)** | E_C = E_e(180°) = (2 E_γ²) / (E_0 + 2 E_γ) | Caída abrupta en el espectro gamma |
