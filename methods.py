"""
Métodos Numéricos para resolver EDOs
Con explicaciones CLARAS y EDUCATIVAS paso a paso
Diseñado para que cualquier estudiante pueda entender
"""


def euler_step_by_step(f, t0, y0, h, n):
    """
    Método de Euler con explicación CLARA y EDUCATIVA.
    """
    pasos = []
    tabla = []
    t, y = t0, y0
    
    # Encabezado explicativo
    pasos.append(f"""
╔══════════════════════════════════════════════════════════════════╗
║          🔵 MÉTODO DE EULER - RESOLUCIÓN COMPLETA               ║
╚══════════════════════════════════════════════════════════════════╝

📋 DATOS DEL PROBLEMA:
   • Condición inicial: y({t0}) = {y0}
   • Paso de tiempo: h = {h}
   • Número de iteraciones: {n}

📐 ¿QUÉ HACE EL MÉTODO DE EULER?
   Calcula el siguiente valor de y usando la fórmula:
   
   ┌─────────────────────────────────────────────┐
   │  y_siguiente = y_actual + h × f(t, y)      │
   │                                             │
   │  Donde f(t, y) es la PENDIENTE en ese punto │
   └─────────────────────────────────────────────┘

   Es como "caminar" siguiendo la pendiente de la curva.

══════════════════════════════════════════════════════════════════
                    CÁLCULOS PASO A PASO
══════════════════════════════════════════════════════════════════
""")
    
    for i in range(n + 1):
        tabla.append((round(t, 6), round(y, 8)))
        
        f_val = f(t, y)
        y_siguiente = y + h * f_val
        
        if i < n:  # No calcular después del último punto
            explicacion = f"""
┌──────────────────────────────────────────────────────────────────┐
│ 📍 ITERACIÓN {i}                                                  
├──────────────────────────────────────────────────────────────────┤
│                                                                  
│  🔹 PUNTO ACTUAL:                                                
│     • Tiempo actual:    t = {t:.4f}                              
│     • Valor actual:     y = {y:.6f}                              
│                                                                  
│  🔹 PASO 1: Calcular la pendiente f(t, y)                       
│     La derivada en este punto nos dice "hacia dónde va" la curva
│                                                                  
│     f({t:.4f}, {y:.6f}) = {f_val:.6f}                           
│     {"↗️ La curva SUBE" if f_val > 0 else "↘️ La curva BAJA" if f_val < 0 else "→ La curva es PLANA"}
│                                                                  
│  🔹 PASO 2: Calcular el incremento                              
│     ¿Cuánto cambia y en un paso h?                              
│                                                                  
│     Δy = h × f(t, y)                                            
│     Δy = {h} × {f_val:.6f}                                      
│     Δy = {h * f_val:.6f}                                        
│                                                                  
│  🔹 PASO 3: Calcular el siguiente valor                         
│     y_nuevo = y_actual + Δy                                     
│                                                                  
│     y_nuevo = {y:.6f} + {h * f_val:.6f}                         
│     y_nuevo = {y_siguiente:.6f}                                 
│                                                                  
│  ✅ RESULTADO: y({t + h:.4f}) ≈ {y_siguiente:.6f}               
│                                                                  
└──────────────────────────────────────────────────────────────────┘
"""
            pasos.append(explicacion)
        
        # Avanzar al siguiente punto
        y = y_siguiente
        t = t + h
    
    # Resumen final
    pasos.append(f"""
══════════════════════════════════════════════════════════════════
                      ✅ CÁLCULO COMPLETADO
══════════════════════════════════════════════════════════════════

📊 RESUMEN DE RESULTADOS:
   • Valor inicial:  y({t0}) = {y0}
   • Valor final:    y({tabla[-1][0]:.4f}) = {tabla[-1][1]:.6f}
   • Total de pasos: {n}

💡 NOTA: Euler es el método más simple pero puede acumular error.
   Para mayor precisión, usa Heun (RK2) o Runge-Kutta 4 (RK4).
""")
    
    return tabla, pasos


def heun_step_by_step(f, t0, y0, h, n):
    """
    Método de Heun (RK2) con explicación CLARA y EDUCATIVA.
    """
    pasos = []
    tabla = []
    t, y = t0, y0
    
    pasos.append(f"""
╔══════════════════════════════════════════════════════════════════╗
║         🟡 MÉTODO DE HEUN (RK2) - RESOLUCIÓN COMPLETA           ║
╚══════════════════════════════════════════════════════════════════╝

📋 DATOS DEL PROBLEMA:
   • Condición inicial: y({t0}) = {y0}
   • Paso de tiempo: h = {h}
   • Número de iteraciones: {n}

📐 ¿CÓMO MEJORA HEUN AL MÉTODO DE EULER?
   
   Euler usa UNA sola pendiente. Heun usa DOS y las promedia:
   
   ┌─────────────────────────────────────────────────────────────┐
   │  1. k₁ = f(t, y)           → Pendiente al INICIO           │
   │  2. k₂ = f(t+h, y+h×k₁)    → Pendiente al FINAL (predicho) │
   │  3. y_nuevo = y + h × (k₁ + k₂) / 2   → PROMEDIO           │
   └─────────────────────────────────────────────────────────────┘
   
   Imagina que caminas: miras la pendiente ahora (k₁), 
   das un paso, miras otra vez (k₂), y usas el PROMEDIO.

══════════════════════════════════════════════════════════════════
                    CÁLCULOS PASO A PASO
══════════════════════════════════════════════════════════════════
""")
    
    for i in range(n + 1):
        tabla.append((round(t, 6), round(y, 8)))
        
        k1 = f(t, y)
        y_pred = y + h * k1  # Predicción de Euler
        k2 = f(t + h, y_pred)
        promedio = (k1 + k2) / 2
        y_siguiente = y + h * promedio
        
        if i < n:
            explicacion = f"""
┌──────────────────────────────────────────────────────────────────┐
│ 📍 ITERACIÓN {i}                                                  
├──────────────────────────────────────────────────────────────────┤
│                                                                  
│  🔹 PUNTO ACTUAL:                                                
│     t = {t:.4f},  y = {y:.6f}                                   
│                                                                  
│  🔹 PASO 1: Calcular pendiente inicial (k₁)                     
│     k₁ = f(t, y) = f({t:.4f}, {y:.6f})                          
│     k₁ = {k1:.6f}                                               
│                                                                  
│  🔹 PASO 2: Predecir con Euler (para calcular k₂)               
│     y_predicho = y + h × k₁                                     
│     y_predicho = {y:.6f} + {h} × {k1:.6f}                       
│     y_predicho = {y_pred:.6f}                                   
│                                                                  
│  🔹 PASO 3: Calcular pendiente al final (k₂)                    
│     k₂ = f(t+h, y_predicho)                                     
│     k₂ = f({t + h:.4f}, {y_pred:.6f})                           
│     k₂ = {k2:.6f}                                               
│                                                                  
│  🔹 PASO 4: Promediar las pendientes                            
│     pendiente_promedio = (k₁ + k₂) / 2                          
│     pendiente_promedio = ({k1:.6f} + {k2:.6f}) / 2              
│     pendiente_promedio = {promedio:.6f}                         
│                                                                  
│  🔹 PASO 5: Calcular el valor CORREGIDO                         
│     y_nuevo = y + h × pendiente_promedio                        
│     y_nuevo = {y:.6f} + {h} × {promedio:.6f}                    
│     y_nuevo = {y_siguiente:.6f}                                 
│                                                                  
│  ✅ RESULTADO: y({t + h:.4f}) ≈ {y_siguiente:.6f}               
│                                                                  
└──────────────────────────────────────────────────────────────────┘
"""
            pasos.append(explicacion)
        
        y = y_siguiente
        t = t + h
    
    pasos.append(f"""
══════════════════════════════════════════════════════════════════
                      ✅ CÁLCULO COMPLETADO
══════════════════════════════════════════════════════════════════

📊 RESUMEN DE RESULTADOS:
   • Valor inicial:  y({t0}) = {y0}
   • Valor final:    y({tabla[-1][0]:.4f}) = {tabla[-1][1]:.6f}
   • Total de pasos: {n}

💡 NOTA: Heun es más preciso que Euler porque CORRIGE usando
   dos pendientes. El error es proporcional a h² (mejor que Euler).
""")
    
    return tabla, pasos


def rk4_step_by_step(f, t0, y0, h, n):
    """
    Método Runge-Kutta 4 con explicación CLARA y EDUCATIVA.
    """
    pasos = []
    tabla = []
    t, y = t0, y0
    
    pasos.append(f"""
╔══════════════════════════════════════════════════════════════════╗
║         🔴 RUNGE-KUTTA 4 (RK4) - RESOLUCIÓN COMPLETA            ║
╚══════════════════════════════════════════════════════════════════╝

📋 DATOS DEL PROBLEMA:
   • Condición inicial: y({t0}) = {y0}
   • Paso de tiempo: h = {h}
   • Número de iteraciones: {n}

📐 ¿POR QUÉ RK4 ES TAN BUENO?
   
   Calcula CUATRO pendientes en diferentes puntos y las promedia
   con pesos especiales (basados en la regla de Simpson):
   
   ┌─────────────────────────────────────────────────────────────┐
   │  k₁ = f(t, y)                    → Pendiente al INICIO     │
   │  k₂ = f(t + h/2, y + h×k₁/2)     → Pendiente MEDIO 1      │
   │  k₃ = f(t + h/2, y + h×k₂/2)     → Pendiente MEDIO 2      │
   │  k₄ = f(t + h, y + h×k₃)         → Pendiente al FINAL     │
   │                                                             │
   │  y_nuevo = y + (h/6) × (k₁ + 2×k₂ + 2×k₃ + k₄)            │
   │                 └───────────┬──────────────┘                │
   │              Promedio ponderado (1:2:2:1)                   │
   └─────────────────────────────────────────────────────────────┘

══════════════════════════════════════════════════════════════════
                    CÁLCULOS PASO A PASO
══════════════════════════════════════════════════════════════════
""")
    
    for i in range(n + 1):
        tabla.append((round(t, 6), round(y, 8)))
        
        k1 = f(t, y)
        k2 = f(t + h/2, y + (h/2) * k1)
        k3 = f(t + h/2, y + (h/2) * k2)
        k4 = f(t + h, y + h * k3)
        promedio = (k1 + 2*k2 + 2*k3 + k4) / 6
        y_siguiente = y + h * promedio
        
        if i < n:
            explicacion = f"""
┌──────────────────────────────────────────────────────────────────┐
│ 📍 ITERACIÓN {i}                                                  
├──────────────────────────────────────────────────────────────────┤
│                                                                  
│  🔹 PUNTO ACTUAL: t = {t:.4f}, y = {y:.6f}                      
│                                                                  
│  🔹 CALCULANDO LAS 4 PENDIENTES:                                
│                                                                  
│     ① k₁ = f(t, y)                                              
│        k₁ = f({t:.4f}, {y:.6f}) = {k1:.6f}                      
│        [Pendiente al inicio del intervalo]                      
│                                                                  
│     ② k₂ = f(t + h/2, y + h×k₁/2)                               
│        k₂ = f({t + h/2:.4f}, {y + (h/2)*k1:.6f}) = {k2:.6f}     
│        [Pendiente en el punto medio, usando k₁]                 
│                                                                  
│     ③ k₃ = f(t + h/2, y + h×k₂/2)                               
│        k₃ = f({t + h/2:.4f}, {y + (h/2)*k2:.6f}) = {k3:.6f}     
│        [Pendiente en el punto medio, usando k₂]                 
│                                                                  
│     ④ k₄ = f(t + h, y + h×k₃)                                   
│        k₄ = f({t + h:.4f}, {y + h*k3:.6f}) = {k4:.6f}           
│        [Pendiente al final del intervalo]                       
│                                                                  
│  🔹 PROMEDIO PONDERADO (1:2:2:1):                               
│     pendiente = (k₁ + 2×k₂ + 2×k₃ + k₄) / 6                     
│     pendiente = ({k1:.4f} + 2×{k2:.4f} + 2×{k3:.4f} + {k4:.4f})/6
│     pendiente = {promedio:.6f}                                  
│                                                                  
│  🔹 VALOR FINAL:                                                
│     y_nuevo = {y:.6f} + {h} × {promedio:.6f}                    
│     y_nuevo = {y_siguiente:.6f}                                 
│                                                                  
│  ✅ RESULTADO: y({t + h:.4f}) ≈ {y_siguiente:.6f}               
│                                                                  
└──────────────────────────────────────────────────────────────────┘
"""
            pasos.append(explicacion)
        
        y = y_siguiente
        t = t + h
    
    pasos.append(f"""
══════════════════════════════════════════════════════════════════
                      ✅ CÁLCULO COMPLETADO
══════════════════════════════════════════════════════════════════

📊 RESUMEN DE RESULTADOS:
   • Valor inicial:  y({t0}) = {y0}
   • Valor final:    y({tabla[-1][0]:.4f}) = {tabla[-1][1]:.6f}
   • Total de pasos: {n}

🏆 RK4 es el método más preciso. El error es proporcional a h⁴,
   lo que significa que es MUCHO MÁS EXACTO que Euler o Heun.
   Es el estándar en ingeniería y simulaciones profesionales.
""")
    
    return tabla, pasos


# ═══════════════════════════════════════════════════════════════
# Versiones rápidas sin explicación (para comparación y gráficas)
# ═══════════════════════════════════════════════════════════════

def euler(f, t0, y0, h, n):
    """Euler rápido"""
    t, y = t0, y0
    tabla = [(t, y)]
    for _ in range(n):
        y = y + h * f(t, y)
        t = t + h
        tabla.append((round(t, 6), round(y, 8)))
    return tabla


def heun(f, t0, y0, h, n):
    """Heun rápido"""
    t, y = t0, y0
    tabla = [(t, y)]
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + h, y + h * k1)
        y = y + (h / 2) * (k1 + k2)
        t = t + h
        tabla.append((round(t, 6), round(y, 8)))
    return tabla


def rk4(f, t0, y0, h, n):
    """RK4 rápido"""
    t, y = t0, y0
    tabla = [(t, y)]
    for _ in range(n):
        k1 = f(t, y)
        k2 = f(t + h/2, y + (h/2) * k1)
        k3 = f(t + h/2, y + (h/2) * k2)
        k4 = f(t + h, y + h * k3)
        y = y + (h/6) * (k1 + 2*k2 + 2*k3 + k4)
        t = t + h
        tabla.append((round(t, 6), round(y, 8)))
    return tabla
