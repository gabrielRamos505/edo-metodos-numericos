"""
Editor de Ecuaciones Compacto e Intuitivo
Versión optimizada para mejor uso del espacio
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton,
    QLabel, QFrame, QGridLayout, QComboBox, QGroupBox
)
from PySide6.QtCore import Qt, Signal, QTimer
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application


class EquationEditor(QWidget):
    """
    Editor de ecuaciones compacto con vista previa en tiempo real
    """
    
    equation_changed = Signal(str, bool)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.timer_preview = QTimer()
        self.timer_preview.setSingleShot(True)
        self.timer_preview.timeout.connect(self._actualizar_preview)
        self._setup_ui()
    
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        # ═══════════════════════════════════════════════════════════
        # ÁREA PRINCIPAL DE ENTRADA
        # ═══════════════════════════════════════════════════════════
        main_frame = QFrame()
        main_frame.setStyleSheet("""
            QFrame {
                background-color: #161b22;
                border: 2px solid #30363d;
                border-radius: 10px;
                padding: 10px;
            }
        """)
        main_layout = QVBoxLayout(main_frame)
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(12, 10, 12, 10)
        
        # Fila 1: Entrada + Ejemplos + Estado
        row1 = QHBoxLayout()
        row1.setSpacing(10)
        
        # Label y' =
        lbl_eq = QLabel("y' =")
        lbl_eq.setStyleSheet("font-size: 20px; font-weight: bold; color: #58a6ff;")
        row1.addWidget(lbl_eq)
        
        # Campo de texto
        self.txt_ecuacion = QLineEdit()
        self.txt_ecuacion.setPlaceholderText("Ej: y + t, sin(t)*y, exp(t) - y")
        self.txt_ecuacion.setStyleSheet("""
            QLineEdit {
                background-color: #0d1117;
                border: 2px solid #30363d;
                border-radius: 6px;
                padding: 8px 12px;
                color: #e6edf3;
                font-size: 16px;
                font-family: 'Consolas', monospace;
            }
            QLineEdit:focus { border-color: #58a6ff; }
        """)
        self.txt_ecuacion.textChanged.connect(self._on_text_changed)
        row1.addWidget(self.txt_ecuacion, 1)
        
        # Dropdown de ejemplos
        self.combo_ejemplos = QComboBox()
        self.combo_ejemplos.addItem("📋 Ejemplos", "")
        ejemplos = [
            ("y + t", "Lineal"),
            ("y", "Exponencial"),
            ("-2*y", "Decaimiento"),
            ("sin(t)", "Seno"),
            ("y**2 - t", "No lineal"),
            ("y*(1-y)", "Logística"),
        ]
        for ecuacion, nombre in ejemplos:
            self.combo_ejemplos.addItem(f"{nombre}: {ecuacion}", ecuacion)
        self.combo_ejemplos.setStyleSheet("""
            QComboBox {
                background-color: #21262d;
                border: 1px solid #30363d;
                border-radius: 6px;
                padding: 8px 12px;
                color: #e6edf3;
                min-width: 150px;
            }
            QComboBox::drop-down { border: none; }
        """)
        self.combo_ejemplos.currentIndexChanged.connect(self._on_ejemplo_seleccionado)
        row1.addWidget(self.combo_ejemplos)
        
        # Estado
        self.lbl_estado = QLabel("⚪")
        self.lbl_estado.setStyleSheet("font-size: 18px;")
        row1.addWidget(self.lbl_estado)
        
        main_layout.addLayout(row1)
        
        # Fila 2: Vista previa + Botones de símbolos compactos
        row2 = QHBoxLayout()
        row2.setSpacing(10)
        
        # Vista previa
        self.lbl_preview = QLabel("Ingresa una ecuación...")
        self.lbl_preview.setStyleSheet("""
            QLabel {
                background-color: #0d1117;
                border: 1px solid #21262d;
                border-radius: 6px;
                padding: 8px 15px;
                font-size: 16px;
                color: #8b949e;
                font-family: 'Cambria Math', serif;
            }
        """)
        self.lbl_preview.setMinimumHeight(40)
        row2.addWidget(self.lbl_preview, 1)
        
        # Botones de símbolos compactos
        simbolos = [
            ("sin", "sin(t)"), ("cos", "cos(t)"), ("eˣ", "exp(t)"),
            ("ln", "log(t)"), ("√", "sqrt(t)"), ("t²", "t**2"),
            ("y²", "y**2"), ("π", "pi"),
        ]
        
        for texto, insertar in simbolos:
            btn = QPushButton(texto)
            btn.setFixedSize(40, 32)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #21262d;
                    border: 1px solid #30363d;
                    border-radius: 4px;
                    color: #e6edf3;
                    font-size: 12px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #30363d;
                    border-color: #58a6ff;
                }
            """)
            btn.clicked.connect(lambda checked, t=insertar: self._insertar_texto(t))
            row2.addWidget(btn)
        
        main_layout.addLayout(row2)
        
        layout.addWidget(main_frame)
    
    def _on_text_changed(self, text):
        self.timer_preview.start(200)
    
    def _actualizar_preview(self):
        texto = self.txt_ecuacion.text().strip()
        
        if not texto:
            self.lbl_preview.setText("Ingresa una ecuación...")
            self.lbl_preview.setStyleSheet("""
                QLabel {
                    background-color: #0d1117;
                    border: 1px solid #21262d;
                    border-radius: 6px;
                    padding: 8px 15px;
                    font-size: 16px;
                    color: #8b949e;
                }
            """)
            self.lbl_estado.setText("⚪")
            self.equation_changed.emit("", False)
            return
        
        try:
            texto_limpio = texto.replace('^', '**')
            t, y = sp.symbols('t y')
            local_dict = {
                't': t, 'y': y,
                'sin': sp.sin, 'cos': sp.cos, 'tan': sp.tan,
                'exp': sp.exp, 'log': sp.log, 'sqrt': sp.sqrt,
                'pi': sp.pi, 'E': sp.E, 'e': sp.E
            }
            transformations = standard_transformations + (implicit_multiplication_application,)
            expr = parse_expr(texto_limpio, local_dict=local_dict, transformations=transformations)
            
            preview = self._latex_a_unicode(expr)
            self.lbl_preview.setText(f"y' = {preview}")
            self.lbl_preview.setStyleSheet("""
                QLabel {
                    background-color: #0d1117;
                    border: 1px solid #3fb950;
                    border-radius: 6px;
                    padding: 8px 15px;
                    font-size: 18px;
                    color: #3fb950;
                    font-family: 'Cambria Math', serif;
                }
            """)
            self.lbl_estado.setText("✅")
            self.equation_changed.emit(texto, True)
            
        except Exception as e:
            self.lbl_preview.setText(f"y' = {texto}  ⚠️")
            self.lbl_preview.setStyleSheet("""
                QLabel {
                    background-color: #0d1117;
                    border: 1px solid #f85149;
                    border-radius: 6px;
                    padding: 8px 15px;
                    font-size: 16px;
                    color: #f85149;
                }
            """)
            self.lbl_estado.setText("❌")
            self.equation_changed.emit(texto, False)
    
    def _latex_a_unicode(self, expr):
        texto = str(expr)
        reemplazos = [
            ('**2', '²'), ('**3', '³'), ('**', '^'),
            ('*', '·'), ('sqrt', '√'), ('exp', 'e^'),
            ('pi', 'π'),
        ]
        for old, new in reemplazos:
            texto = texto.replace(old, new)
        return texto
    
    def _insertar_texto(self, texto):
        cursor_pos = self.txt_ecuacion.cursorPosition()
        current = self.txt_ecuacion.text()
        nuevo = current[:cursor_pos] + texto + current[cursor_pos:]
        self.txt_ecuacion.setText(nuevo)
        self.txt_ecuacion.setCursorPosition(cursor_pos + len(texto))
        self.txt_ecuacion.setFocus()
    
    def _on_ejemplo_seleccionado(self, index):
        ecuacion = self.combo_ejemplos.currentData()
        if ecuacion:
            self.txt_ecuacion.setText(ecuacion)
            self.combo_ejemplos.setCurrentIndex(0)
    
    def get_equation(self):
        return self.txt_ecuacion.text().strip()
    
    def set_equation(self, text):
        self.txt_ecuacion.setText(text)
