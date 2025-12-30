"""
Módulo de utilidades para el Solver de EDO
Funciones de parseo, validación y conversión
"""

import sympy as sp
from sympy import symbols, sympify, exp, sin, cos, tan, log, sqrt, pi, E
from sympy.parsing.sympy_parser import (
    parse_expr, standard_transformations, 
    implicit_multiplication_application, convert_xor
)
import numpy as np


# Símbolos globales
t, y = symbols('t y', real=True)


def parsear_ecuacion(ecuacion_str):
    """
    Parsea una ecuación diferencial escrita por el usuario.
    
    Args:
        ecuacion_str: String tipo "y + t*exp(t)" o "sin(t)*y"
    
    Returns:
        tuple: (expresión sympy, función numérica, éxito, mensaje_error)
    
    Ejemplos:
        >>> parsear_ecuacion("y + t")
        (y + t, <function>, True, "")
        >>> parsear_ecuacion("sin(t)*y + exp(t)")
        (sin(t)*y + exp(t), <function>, True, "")
    """
    try:
        # Limpiar entrada
        ecuacion_str = ecuacion_str.strip()
        
        if not ecuacion_str:
            return None, None, False, "La ecuación está vacía"
        
        # Reemplazos comunes para facilitar entrada
        replacements = {
            '^': '**',           # Potencias
            'sen': 'sin',        # Español
            'tg': 'tan',         # Español
            'ln': 'log',         # Logaritmo natural
            'e^': 'exp(',        # e^x → exp(x)
            'e**': 'exp(',       # e**x → exp(x)
        }
        
        for old, new in replacements.items():
            ecuacion_str = ecuacion_str.replace(old, new)
        
        # Transformaciones para parsing flexible
        transformations = standard_transformations + (
            implicit_multiplication_application,
            convert_xor,
        )
        
        # Parsear a expresión simbólica
        local_dict = {
            't': t, 'y': y,
            'exp': exp, 'sin': sin, 'cos': cos, 'tan': tan,
            'log': log, 'sqrt': sqrt, 'pi': pi, 'e': E
        }
        
        expr = parse_expr(ecuacion_str, local_dict=local_dict, 
                         transformations=transformations)
        
        # Crear función numérica
        f_num = crear_funcion_numerica(expr)
        
        return expr, f_num, True, ""
        
    except Exception as e:
        return None, None, False, f"Error al parsear: {str(e)}"


def crear_funcion_numerica(expr):
    """
    Convierte una expresión sympy a función numérica.
    
    Args:
        expr: Expresión sympy
    
    Returns:
        function: Función f(t_val, y_val) -> float
    """
    # Lambdify con numpy para evaluación rápida
    f_lambda = sp.lambdify((t, y), expr, modules=['numpy'])
    
    def f(t_val, y_val):
        try:
            result = float(f_lambda(t_val, y_val))
            return result
        except:
            return float('nan')
    
    return f


def validar_parametros(t0_str, y0_str, tf_str, h_str):
    """
    Valida los parámetros numéricos de entrada.
    
    Returns:
        tuple: (t0, y0, tf, h, n_pasos, valido, mensaje_error)
    """
    try:
        t0 = float(t0_str)
        y0 = float(y0_str)
        tf = float(tf_str)
        h = float(h_str)
        
        if h <= 0:
            return None, None, None, None, 0, False, "El paso h debe ser positivo"
        
        if tf <= t0:
            return None, None, None, None, 0, False, "t_final debe ser mayor que t₀"
        
        n = int((tf - t0) / h)
        
        if n > 1000:
            return None, None, None, None, 0, False, "Demasiados pasos (>1000). Aumenta h"
        
        if n < 1:
            return None, None, None, None, 0, False, "Muy pocos pasos. Reduce h o aumenta t_final"
        
        return t0, y0, tf, h, n, True, ""
        
    except ValueError as e:
        return None, None, None, None, 0, False, f"Error en parámetros: {str(e)}"


def formatear_numero(num, decimales=6):
    """Formatear número con precisión controlada"""
    if abs(num) < 1e-10:
        return "0"
    elif abs(num) > 1e6 or abs(num) < 1e-4:
        return f"{num:.{decimales}e}"
    else:
        return f"{num:.{decimales}f}"


def generar_tabla_texto(datos, encabezados=("t", "y(t)")):
    """
    Genera tabla formateada como texto.
    
    Args:
        datos: Lista de tuplas (t, y)
        encabezados: Tuplas con nombres de columnas
    
    Returns:
        str: Tabla formateada
    """
    lineas = []
    separador = "─" * 45
    
    lineas.append(separador)
    lineas.append(f"│ {'Paso':>5} │ {encabezados[0]:>12} │ {encabezados[1]:>18} │")
    lineas.append(separador)
    
    for i, (t_val, y_val) in enumerate(datos):
        t_str = formatear_numero(t_val, 4)
        y_str = formatear_numero(y_val, 8)
        lineas.append(f"│ {i:>5} │ {t_str:>12} │ {y_str:>18} │")
    
    lineas.append(separador)
    
    return "\n".join(lineas)
