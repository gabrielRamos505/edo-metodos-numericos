"""
Módulo Tutorial - Teoría y explicaciones didácticas
"""


def teoria_general():
    """
    Explicación general sobre PVI y métodos numéricos.
    """
    return """
╔══════════════════════════════════════════════════════════════════╗
║                  📚 TEORÍA DE MÉTODOS NUMÉRICOS                 ║
╚══════════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 ¿QUÉ ES UN PROBLEMA DE VALOR INICIAL (PVI)?

Un PVI consiste en encontrar una función y(t) que satisfaga:

   1️⃣ Una Ecuación Diferencial:  y' = f(t, y)
   2️⃣ Una Condición Inicial:    y(t₀) = y₀

Ejemplo:
   y' = y + t      con y(0) = 1
   
   Esto significa: "encontrar y(t) tal que su derivada 
   sea igual a y + t, y que en t=0 valga 1"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 ¿POR QUÉ MÉTODOS NUMÉRICOS?

Muchas EDOs NO tienen solución analítica cerrada.
Por ejemplo: y' = y² + sin(t·y) no se puede resolver con fórmulas.

Los métodos numéricos aproximan la solución calculando valores 
discretos en pasos de tamaño h:

   t₀ → t₁ → t₂ → ... → tₙ
   y₀ → y₁ → y₂ → ... → yₙ

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 COMPARACIÓN DE MÉTODOS

│ Método  │ Orden │ Error Local │ Precisión │ Costo    │
├─────────┼───────┼─────────────┼───────────┼──────────┤
│ Euler   │   1   │    O(h²)    │   Baja    │  Bajo    │
│ Heun    │   2   │    O(h³)    │   Media   │  Medio   │
│ RK4     │   4   │    O(h⁵)    │   Alta    │  Alto    │

💡 Regla general: Menor h → Mayor precisión pero más cálculos

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


def teoria_euler():
    """
    Teoría del método de Euler.
    """
    return """
╔══════════════════════════════════════════════════════════════════╗
║              🔵 MÉTODO DE EULER (Orden 1)                       ║
╚══════════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📐 IDEA GEOMÉTRICA

El método de Euler aproxima la curva solución usando la recta 
tangente en cada punto:

         y │        ╱
           │       ╱● y₂
           │      ╱
           │     ╱● y₁         ← Aproximación lineal
           │    ╱
           │   ● y₀
           └───┼───┼───┼──────► t
               t₀  t₁  t₂

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 FÓRMULA DE EULER

                ╭─────────────────────────────────╮
                │  yₙ₊₁ = yₙ + h · f(tₙ, yₙ)     │
                ╰─────────────────────────────────╯

Donde:
   • yₙ = valor actual de y
   • h = tamaño del paso (Δt)
   • f(tₙ, yₙ) = pendiente (derivada) en el punto actual
   • yₙ₊₁ = valor aproximado en el siguiente punto

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ CARACTERÍSTICAS

   ✅ Ventajas:
      • Simple de entender e implementar
      • Rápido computacionalmente
      
   ❌ Desventajas:
      • Baja precisión (error ∝ h)
      • Puede divergir para h grandes
      • Acumula error en cálculos largos

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


def teoria_heun():
    """
    Teoría del método de Heun (RK2).
    """
    return """
╔══════════════════════════════════════════════════════════════════╗
║         🟡 MÉTODO DE HEUN / RUNGE-KUTTA 2 (Orden 2)             ║
╚══════════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📐 IDEA: CORREGIR LA PENDIENTE

Euler usa solo la pendiente inicial. Heun mejora esto:
1. Predice con Euler
2. Calcula pendiente en el punto predicho
3. Usa el PROMEDIO de ambas pendientes

         y │          ╱
           │         ╱ k₂ (pendiente final)
           │        ●
           │       ╱
           │  k₁ ╱   ← k₁ (pendiente inicial)  
           │    ●
           └────┼────┼──────► t
                tₙ  tₙ₊₁

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 FÓRMULAS DE HEUN

   ╭─────────────────────────────────────────────────────╮
   │  k₁ = f(tₙ, yₙ)                → pendiente inicial │
   │  k₂ = f(tₙ + h, yₙ + h·k₁)     → pendiente final   │
   │                                                     │
   │  yₙ₊₁ = yₙ + (h/2)(k₁ + k₂)   → promedio          │
   ╰─────────────────────────────────────────────────────╯

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 ALGORITMO PASO A PASO

   PASO 1: Calcular pendiente inicial k₁ = f(tₙ, yₙ)
   PASO 2: Predecir con Euler: y_pred = yₙ + h·k₁
   PASO 3: Calcular pendiente final k₂ = f(tₙ+h, y_pred)
   PASO 4: Corregir: yₙ₊₁ = yₙ + (h/2)·(k₁ + k₂)

⚡ Error local: O(h³)  →  Mucho mejor que Euler

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


def teoria_rk4():
    """
    Teoría del método Runge-Kutta de orden 4.
    """
    return """
╔══════════════════════════════════════════════════════════════════╗
║            🔴 MÉTODO RUNGE-KUTTA 4 (Orden 4)                    ║
╚══════════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏆 EL MÉTODO MÁS POPULAR EN INGENIERÍA

RK4 calcula CUATRO pendientes y las promedia con pesos:

         y │                ●───────● k₄
           │          k₃ ●──┘
           │          k₂ ●
           │         ╱
           │   k₁  ●
           │      ╱
           │     ●
           └─────┼────────┼──────────► t
                 tₙ    tₙ+h/2    tₙ+h

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 FÓRMULAS DE RK4

   ╭─────────────────────────────────────────────────────────────╮
   │  k₁ = f(tₙ, yₙ)                    → inicio                │
   │  k₂ = f(tₙ + h/2, yₙ + h·k₁/2)     → punto medio con k₁   │
   │  k₃ = f(tₙ + h/2, yₙ + h·k₂/2)     → punto medio con k₂   │
   │  k₄ = f(tₙ + h, yₙ + h·k₃)         → final con k₃         │
   │                                                             │
   │  yₙ₊₁ = yₙ + (h/6)(k₁ + 2k₂ + 2k₃ + k₄)                   │
   ╰─────────────────────────────────────────────────────────────╯

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔬 ¿POR QUÉ LOS PESOS 1-2-2-1?

Los pesos 1/6, 2/6, 2/6, 1/6 vienen de la regla de Simpson:

   ∫f dx ≈ (Δx/6)[f₀ + 4f₁ + f₂]

El punto medio se evalúa DOS veces (k₂ y k₃) para mayor precisión.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ VENTAJAS DE RK4

   • Error local: O(h⁵) - muy preciso
   • Estable para la mayoría de problemas
   • Balance óptimo precisión/costo
   • Usado en simuladores profesionales

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


def teoria_analitica():
    """
    Teoría sobre solución analítica.
    """
    return """
╔══════════════════════════════════════════════════════════════════╗
║            📐 SOLUCIÓN ANALÍTICA (Exacta)                       ║
╚══════════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 ¿QUÉ ES UNA SOLUCIÓN ANALÍTICA?

Es una fórmula matemática EXACTA que describe y(t) para todo t:

   Ejemplo: y' = y  con  y(0) = 1
   Solución analítica: y(t) = eᵗ

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📌 TIPOS DE EDOS RESOLUBLES ANALÍTICAMENTE

   1. Separables:      y' = f(t)·g(y)
   2. Lineales:        y' + p(t)·y = q(t)
   3. Exactas:         M(t,y)dt + N(t,y)dy = 0
   4. Bernoulli:       y' + p(t)·y = q(t)·yⁿ
   5. Homogéneas:      y' = f(y/t)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 USAMOS SYMPY

SymPy es una biblioteca de matemáticas simbólicas que intenta 
encontrar la solución exacta usando técnicas algebraicas.

Si no encuentra solución, usamos métodos numéricos.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


def obtener_teoria(metodo):
    """
    Retorna la teoría según el método seleccionado.
    
    Args:
        metodo: 'euler', 'heun', 'rk4', 'analitica', o 'general'
    
    Returns:
        str: Texto de la teoría
    """
    teorias = {
        'general': teoria_general(),
        'euler': teoria_euler(),
        'heun': teoria_heun(),
        'rk4': teoria_rk4(),
        'analitica': teoria_analitica(),
    }
    
    return teorias.get(metodo.lower(), teoria_general())
