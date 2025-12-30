"""
Módulo para resolver EDOs analíticamente usando SymPy
"""

import sympy as sp
from sympy import symbols, Function, Eq, dsolve, exp, sin, cos, tan, log, sqrt, pi
from sympy.parsing.sympy_parser import (
    parse_expr, standard_transformations,
    implicit_multiplication_application
)
import numpy as np


def resolver_analitico(edo_str, t0, y0):
    """
    Intenta resolver analíticamente una EDO de primer orden.
    
    Args:
        edo_str: String de la ecuación, ej: "y + t*exp(t)"
        t0: Valor inicial de t
        y0: Valor inicial de y
    
    Returns:
        dict: {
            'exito': bool,
            'solucion_general': expresión sympy,
            'solucion_particular': expresión sympy con condición inicial,
            'solucion_latex': string LaTeX,
            'solucion_texto': string legible,
            'funcion_evaluable': función f(t) -> y,
            'error': mensaje de error si falla
        }
    """
    try:
        # Definir símbolos
        t = sp.Symbol('t', real=True)
        y = sp.Function('y')
        
        # Reemplazos comunes
        edo_str = edo_str.replace('^', '**').replace('sen', 'sin').replace('tg', 'tan')
        
        # Diccionario local para parsing
        local_dict = {
            't': t, 'y': y(t),
            'exp': sp.exp, 'sin': sp.sin, 'cos': sp.cos,
            'tan': sp.tan, 'log': sp.log, 'sqrt': sp.sqrt,
            'pi': sp.pi, 'e': sp.E
        }
        
        # Parsear el lado derecho de y' = f(t, y)
        transformations = standard_transformations + (implicit_multiplication_application,)
        
        # Parsear expresión
        f_expr = parse_expr(edo_str, local_dict=local_dict, 
                           transformations=transformations)
        
        # Construir ecuación diferencial: y'(t) = f(t, y)
        ecuacion = Eq(sp.diff(y(t), t), f_expr)
        
        # Intentar resolver
        try:
            solucion_general = dsolve(ecuacion, y(t))
        except NotImplementedError:
            return {
                'exito': False,
                'error': "Esta ecuación no tiene solución analítica conocida por SymPy"
            }
        
        # Aplicar condición inicial
        try:
            # Extraer constante C1
            C1 = sp.Symbol('C1')
            
            # Evaluar en t0 para encontrar C1
            eq_condicion = solucion_general.rhs.subs(t, t0) - y0
            valor_C1 = sp.solve(eq_condicion, C1)
            
            if valor_C1:
                solucion_particular = solucion_general.rhs.subs(C1, valor_C1[0])
            else:
                solucion_particular = solucion_general.rhs
                
        except Exception:
            solucion_particular = solucion_general.rhs
        
        # Simplificar
        solucion_particular = sp.simplify(solucion_particular)
        
        # Crear función evaluable
        try:
            f_lambda = sp.lambdify(t, solucion_particular, modules=['numpy'])
            
            def func_evaluable(t_val):
                try:
                    return float(f_lambda(t_val))
                except:
                    return float('nan')
        except:
            func_evaluable = None
        
        return {
            'exito': True,
            'solucion_general': solucion_general,
            'solucion_particular': solucion_particular,
            'solucion_latex': sp.latex(solucion_particular),
            'solucion_texto': str(solucion_particular),
            'funcion_evaluable': func_evaluable,
            'error': None
        }
        
    except Exception as e:
        return {
            'exito': False,
            'error': f"Error al resolver: {str(e)}"
        }


def evaluar_solucion_analitica(funcion, t_valores):
    """
    Evalúa la solución analítica en una lista de valores t.
    
    Args:
        funcion: Función evaluable f(t) -> y
        t_valores: Lista de valores t
    
    Returns:
        list: Lista de valores y correspondientes
    """
    if funcion is None:
        return [float('nan')] * len(t_valores)
    
    return [funcion(t_val) for t_val in t_valores]


def generar_explicacion_analitica(edo_str, resultado):
    """
    Genera una explicación paso a paso de la solución analítica.
    
    Returns:
        str: Texto explicativo
    """
    if not resultado['exito']:
        return f"""
❌ NO SE PUDO RESOLVER ANALÍTICAMENTE

Ecuación: y' = {edo_str}

Razón: {resultado['error']}

💡 Sugerencia: Usa los métodos numéricos (Euler, Heun, RK4) para obtener 
   una aproximación de la solución.
"""
    
    return f"""
✅ SOLUCIÓN ANALÍTICA ENCONTRADA

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 ECUACIÓN ORIGINAL:
   y' = {edo_str}

📐 SOLUCIÓN GENERAL:
   {resultado['solucion_general']}

🎯 SOLUCIÓN PARTICULAR (con condición inicial):
   y(t) = {resultado['solucion_texto']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 LaTeX: {resultado['solucion_latex']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
