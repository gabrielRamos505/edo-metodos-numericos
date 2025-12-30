"""
═══════════════════════════════════════════════════════════════════════════════
                    SOLVER DE ECUACIONES DIFERENCIALES
                     Métodos Numéricos para PVI
                              
    Desarrollado con PySide6 + Matplotlib + SymPy + ReportLab
═══════════════════════════════════════════════════════════════════════════════
"""

import sys
import os
import tempfile
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMessageBox, QFileDialog
)
from PySide6.QtCore import QTimer
from PySide6.QtGui import QFont

# Módulos locales
from ui_main import Ui_MainWindow
from utils import parsear_ecuacion, validar_parametros, generar_tabla_texto
from methods import (
    euler_step_by_step, heun_step_by_step, rk4_step_by_step,
    euler, heun, rk4
)
from analytic import resolver_analitico, generar_explicacion_analitica
from tutorial import obtener_teoria, teoria_general
from pdf_export import exportar_pdf


class MainWindow(QMainWindow, Ui_MainWindow):
    """
    Ventana principal del Solver de EDO.
    Conecta la interfaz con la lógica de cálculo.
    """
    
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("🧮 Solver de Ecuaciones Diferenciales - Métodos Numéricos")
        
        # Variables de estado
        self.datos_actuales = []
        self.ecuacion_actual = ""
        self.metodo_actual = ""
        self.funcion_actual = None
        
        # Conectar eventos
        self._conectar_botones()
        
        # Mostrar bienvenida
        self._mostrar_bienvenida()
    
    def _conectar_botones(self):
        """Conectar todos los botones a sus funciones"""
        self.btn_analitico.clicked.connect(self.resolver_analitico)
        self.btn_euler.clicked.connect(self.resolver_euler)
        self.btn_heun.clicked.connect(self.resolver_heun)
        self.btn_rk4.clicked.connect(self.resolver_rk4)
        self.btn_comparar.clicked.connect(self.comparar_metodos)
        self.btn_simulacion.clicked.connect(self.simular_paso_a_paso)
        self.btn_pdf.clicked.connect(self.guardar_pdf)
    
    def _mostrar_bienvenida(self):
        """Mostrar mensaje de bienvenida"""
        bienvenida = """
╔══════════════════════════════════════════════════════════════════╗
║           🧮 BIENVENIDO AL SOLVER DE EDO                        ║
╚══════════════════════════════════════════════════════════════════╝

Este software resuelve Problemas de Valor Inicial (PVI) usando:

   📐 Solución Analítica (SymPy)
   🔵 Método de Euler
   🟡 Método de Heun (RK2)  
   🔴 Método de Runge-Kutta 4 (RK4)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 CÓMO USAR:

1. Ingresa la ecuación diferencial (lado derecho de y' = ...)
   Ejemplos: 
      • y + t
      • sin(t)*y
      • t**2 - y
      • y + t*exp(t)

2. Configura los parámetros:
   • t₀, y₀: condición inicial
   • t_final: hasta dónde calcular
   • h: tamaño del paso

3. Selecciona un método y observa:
   • 📚 Teoría del método
   • 📋 Cálculos paso a paso
   • 📊 Tabla de resultados
   • 📈 Gráfica de la solución

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        self.txt_teoria.setText(bienvenida)
        self.txt_salida.setText("👆 Ingresa una ecuación y selecciona un método para comenzar...")
    
    def _obtener_parametros(self):
        """Obtener y validar parámetros de la interfaz"""
        # Validar parámetros numéricos
        t0, y0, tf, h, n, valido, error = validar_parametros(
            self.txt_t0.text(),
            self.txt_y0.text(),
            self.txt_tf.text(),
            self.txt_h.text()
        )
        
        if not valido:
            QMessageBox.warning(self, "Error en Parámetros", error)
            return None
        
        # Parsear ecuación
        ecuacion_str = self.txt_ecuacion.text().strip()
        if not ecuacion_str:
            QMessageBox.warning(self, "Error", "Ingresa una ecuación diferencial")
            return None
        
        expr, f_num, exito, error = parsear_ecuacion(ecuacion_str)
        
        if not exito:
            QMessageBox.warning(self, "Error en Ecuación", error)
            return None
        
        return {
            't0': t0, 'y0': y0, 'tf': tf, 'h': h, 'n': n,
            'ecuacion_str': ecuacion_str, 'expr': expr, 'f': f_num
        }
    
    def _mostrar_resultados(self, tabla, pasos, nombre_metodo):
        """Mostrar resultados en la interfaz"""
        # Guardar estado
        self.datos_actuales = tabla
        self.metodo_actual = nombre_metodo
        self.ecuacion_actual = self.txt_ecuacion.text().strip()
        
        # Mostrar cálculos paso a paso
        texto_pasos = "\n".join(pasos)
        self.txt_salida.setText(texto_pasos)
        
        # Mostrar tabla
        tabla_texto = generar_tabla_texto(tabla)
        self.txt_tabla.setText(tabla_texto)
        
        # Cambiar a tab de cálculos
        self.tabs.setCurrentIndex(1)
        
        # Graficar
        t_vals = [p[0] for p in tabla]
        y_vals = [p[1] for p in tabla]
        self.grafica.clear()
        self.grafica.plot(t_vals, y_vals, nombre_metodo)
    
    # ═══════════════════════════════════════════════════════════════
    # MÉTODOS DE RESOLUCIÓN
    # ═══════════════════════════════════════════════════════════════
    
    def resolver_analitico(self):
        """Resolver la ecuación analíticamente con SymPy"""
        params = self._obtener_parametros()
        if not params:
            return
        
        # Mostrar teoría
        self.txt_teoria.setText(obtener_teoria('analitica'))
        
        # Resolver
        resultado = resolver_analitico(
            params['ecuacion_str'], 
            params['t0'], 
            params['y0']
        )
        
        # Mostrar explicación
        explicacion = generar_explicacion_analitica(params['ecuacion_str'], resultado)
        self.txt_salida.setText(explicacion)
        
        if resultado['exito']:
            # Generar puntos para graficar
            import numpy as np
            t_vals = np.linspace(params['t0'], params['tf'], 100)
            
            try:
                y_vals = [resultado['funcion_evaluable'](t) for t in t_vals]
                
                # Guardar datos para PDF
                self.datos_actuales = list(zip(t_vals, y_vals))
                self.metodo_actual = "Analítica"
                self.ecuacion_actual = params['ecuacion_str']
                
                # Generar tabla discretizada para mostrar
                t_discreto = [params['t0'] + i * params['h'] for i in range(params['n'] + 1)]
                y_discreto = [resultado['funcion_evaluable'](t) for t in t_discreto]
                tabla_texto = generar_tabla_texto(list(zip(t_discreto, y_discreto)))
                self.txt_tabla.setText(tabla_texto)
                
                # Graficar
                self.grafica.clear()
                self.grafica.plot(t_vals, y_vals, "Analítica")
                
            except Exception as e:
                QMessageBox.warning(self, "Error", f"No se pudo evaluar la solución: {e}")
        
        self.tabs.setCurrentIndex(1)
    
    def resolver_euler(self):
        """Resolver con método de Euler"""
        params = self._obtener_parametros()
        if not params:
            return
        
        # Mostrar teoría
        self.txt_teoria.setText(teoria_general() + obtener_teoria('euler'))
        
        # Calcular
        tabla, pasos = euler_step_by_step(
            params['f'], params['t0'], params['y0'], 
            params['h'], params['n']
        )
        
        self._mostrar_resultados(tabla, pasos, "Euler")
    
    def resolver_heun(self):
        """Resolver con método de Heun (RK2)"""
        params = self._obtener_parametros()
        if not params:
            return
        
        # Mostrar teoría
        self.txt_teoria.setText(teoria_general() + obtener_teoria('heun'))
        
        # Calcular
        tabla, pasos = heun_step_by_step(
            params['f'], params['t0'], params['y0'],
            params['h'], params['n']
        )
        
        self._mostrar_resultados(tabla, pasos, "Heun")
    
    def resolver_rk4(self):
        """Resolver con método Runge-Kutta 4"""
        params = self._obtener_parametros()
        if not params:
            return
        
        # Mostrar teoría
        self.txt_teoria.setText(teoria_general() + obtener_teoria('rk4'))
        
        # Calcular
        tabla, pasos = rk4_step_by_step(
            params['f'], params['t0'], params['y0'],
            params['h'], params['n']
        )
        
        self._mostrar_resultados(tabla, pasos, "RK4")
    
    def comparar_metodos(self):
        """Comparar todos los métodos numéricos en una gráfica"""
        params = self._obtener_parametros()
        if not params:
            return
        
        # Mostrar teoría de comparación
        self.txt_teoria.setText(teoria_general())
        
        # Calcular con todos los métodos
        tabla_euler = euler(params['f'], params['t0'], params['y0'], 
                           params['h'], params['n'])
        tabla_heun = heun(params['f'], params['t0'], params['y0'],
                        params['h'], params['n'])
        tabla_rk4 = rk4(params['f'], params['t0'], params['y0'],
                       params['h'], params['n'])
        
        # Intentar solución analítica
        resultado_analitico = resolver_analitico(
            params['ecuacion_str'], params['t0'], params['y0']
        )
        
        # Preparar datos para comparación
        data_dict = {
            'Euler': ([p[0] for p in tabla_euler], [p[1] for p in tabla_euler]),
            'Heun': ([p[0] for p in tabla_heun], [p[1] for p in tabla_heun]),
            'RK4': ([p[0] for p in tabla_rk4], [p[1] for p in tabla_rk4]),
        }
        
        if resultado_analitico['exito']:
            import numpy as np
            t_analitico = np.linspace(params['t0'], params['tf'], 100)
            y_analitico = [resultado_analitico['funcion_evaluable'](t) for t in t_analitico]
            data_dict['Analítica'] = (t_analitico, y_analitico)
        
        # Graficar comparación
        self.grafica.plot_multiple(data_dict)
        
        # Mostrar resumen de comparación
        resumen = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 COMPARACIÓN DE MÉTODOS NUMÉRICOS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Ecuación: y' = {params['ecuacion_str']}
Condición inicial: y({params['t0']}) = {params['y0']}
Paso h = {params['h']}
Intervalo: [{params['t0']}, {params['tf']}]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 VALORES FINALES EN t = {params['tf']}:

   🔵 Euler:  y = {tabla_euler[-1][1]:.8f}
   🟡 Heun:   y = {tabla_heun[-1][1]:.8f}
   🔴 RK4:    y = {tabla_rk4[-1][1]:.8f}
"""
        
        if resultado_analitico['exito']:
            y_exacto = resultado_analitico['funcion_evaluable'](params['tf'])
            error_euler = abs(tabla_euler[-1][1] - y_exacto)
            error_heun = abs(tabla_heun[-1][1] - y_exacto)
            error_rk4 = abs(tabla_rk4[-1][1] - y_exacto)
            
            resumen += f"""
   📐 Analítica: y = {y_exacto:.8f}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ ERRORES ABSOLUTOS:

   🔵 Error Euler:  {error_euler:.2e}
   🟡 Error Heun:   {error_heun:.2e}
   🔴 Error RK4:    {error_rk4:.2e}

💡 Como se esperaba, RK4 tiene el menor error.
"""
        
        self.txt_salida.setText(resumen)
        
        # Guardar RK4 como datos actuales (más preciso)
        self.datos_actuales = tabla_rk4
        self.metodo_actual = "Comparación"
        self.ecuacion_actual = params['ecuacion_str']
        
        self.tabs.setCurrentIndex(1)
    
    def simular_paso_a_paso(self):
        """Ejecutar simulación animada paso a paso"""
        params = self._obtener_parametros()
        if not params:
            return
        
        # Preguntar qué método usar
        from PySide6.QtWidgets import QInputDialog
        metodos = ["Euler", "Heun", "RK4"]
        metodo, ok = QInputDialog.getItem(
            self, "Seleccionar Método",
            "Elige el método para la simulación:",
            metodos, 0, False
        )
        
        if not ok:
            return
        
        # Mostrar teoría
        self.txt_teoria.setText(obtener_teoria(metodo.lower()))
        
        # Calcular datos según método
        if metodo == "Euler":
            tabla, pasos = euler_step_by_step(
                params['f'], params['t0'], params['y0'],
                params['h'], params['n']
            )
        elif metodo == "Heun":
            tabla, pasos = heun_step_by_step(
                params['f'], params['t0'], params['y0'],
                params['h'], params['n']
            )
        else:
            tabla, pasos = rk4_step_by_step(
                params['f'], params['t0'], params['y0'],
                params['h'], params['n']
            )
        
        # Preparar datos
        t_vals = [p[0] for p in tabla]
        y_vals = [p[1] for p in tabla]
        
        # Guardar estado
        self.datos_actuales = tabla
        self.metodo_actual = metodo
        self.ecuacion_actual = params['ecuacion_str']
        
        # Índice de paso actual para el callback
        self.paso_simulacion = 0
        self.pasos_texto = pasos
        
        def callback_paso(frame, t, y):
            """Actualizar texto en cada frame de la animación"""
            if frame < len(self.pasos_texto):
                # Mostrar pasos acumulados
                texto = "\n".join(self.pasos_texto[:frame + 1])
                # Usar QTimer para actualizar UI desde hilo principal
                QTimer.singleShot(0, lambda: self.txt_salida.setText(texto))
        
        # Ejecutar animación
        self.txt_salida.setText("🎬 Iniciando simulación paso a paso...")
        self.grafica.animate_build(t_vals, y_vals, metodo, interval=600, callback=callback_paso)
        
        # Mostrar tabla
        tabla_texto = generar_tabla_texto(tabla)
        self.txt_tabla.setText(tabla_texto)
        
        self.tabs.setCurrentIndex(1)
    
    def guardar_pdf(self):
        """Exportar resultados a PDF"""
        if not self.datos_actuales:
            QMessageBox.warning(
                self, "Sin Datos",
                "Primero ejecuta un método para generar datos."
            )
            return
        
        # Obtener parámetros
        try:
            t0 = float(self.txt_t0.text())
            y0 = float(self.txt_y0.text())
            tf = float(self.txt_tf.text())
            h = float(self.txt_h.text())
        except:
            t0, y0, tf, h = 0, 1, 1, 0.1
        
        # Diálogo para guardar
        filepath, _ = QFileDialog.getSaveFileName(
            self, "Guardar PDF",
            f"informe_edo_{self.metodo_actual.lower()}.pdf",
            "PDF Files (*.pdf)"
        )
        
        if not filepath:
            return
        
        # Guardar gráfica temporalmente
        temp_dir = tempfile.gettempdir()
        grafica_path = os.path.join(temp_dir, "grafica_temp.png")
        self.grafica.save_to_png(grafica_path)
        
        try:
            # Exportar PDF
            exportar_pdf(
                nombre_archivo=filepath,
                ecuacion=self.ecuacion_actual,
                metodo=self.metodo_actual,
                t0=t0, y0=y0, h=h, tf=tf,
                datos=self.datos_actuales,
                ruta_grafica=grafica_path,
                autor="Solver EDO - Métodos Numéricos"
            )
            
            QMessageBox.information(
                self, "PDF Guardado",
                f"✅ El informe se guardó exitosamente:\n{filepath}"
            )
            
            # Abrir PDF automáticamente
            os.startfile(filepath)
            
        except Exception as e:
            QMessageBox.critical(
                self, "Error",
                f"No se pudo crear el PDF:\n{str(e)}"
            )
        
        # Limpiar archivo temporal
        try:
            os.remove(grafica_path)
        except:
            pass


# ═══════════════════════════════════════════════════════════════════════════════
# PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    # Crear aplicación
    app = QApplication(sys.argv)
    
    # Configurar fuente por defecto
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Crear y mostrar ventana
    window = MainWindow()
    window.show()
    
    # Ejecutar loop
    sys.exit(app.exec())
