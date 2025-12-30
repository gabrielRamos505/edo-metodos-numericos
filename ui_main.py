"""
Interfaz Principal del Solver de Ecuaciones Diferenciales
Diseño COMPACTO para mejor uso del espacio
"""

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, 
    QPushButton, QTextEdit, QSplitter, QFrame, QGroupBox,
    QGridLayout, QTabWidget
)
from PySide6.QtCore import Qt
from plot_widget import PlotWidget
from equation_editor import EquationEditor


# ═══════════════════════════════════════════════════════════════
# 🎨 TEMA OSCURO PROFESIONAL
# ═══════════════════════════════════════════════════════════════
DARK_STYLESHEET = """
QMainWindow, QWidget {
    background-color: #0d1117;
    color: #e6edf3;
    font-family: 'Segoe UI', sans-serif;
    font-size: 12px;
}

QGroupBox {
    font-weight: bold;
    font-size: 12px;
    border: 1px solid #30363d;
    border-radius: 8px;
    margin-top: 8px;
    padding-top: 8px;
    background-color: #161b22;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
    color: #58a6ff;
}

QLabel { color: #8b949e; }

QLineEdit {
    background-color: #21262d;
    border: 1px solid #30363d;
    border-radius: 6px;
    padding: 8px 10px;
    color: #e6edf3;
    font-size: 13px;
}

QLineEdit:focus {
    border-color: #58a6ff;
}

QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #238636, stop:1 #2ea043);
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    color: white;
    font-weight: bold;
    font-size: 12px;
}

QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #2ea043, stop:1 #3fb950);
}

QPushButton#btn_analitico {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #8957e5, stop:1 #6e40c9);
}

QPushButton#btn_euler {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #1f6feb, stop:1 #388bfd);
}

QPushButton#btn_heun {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #bf8700, stop:1 #d29922);
}

QPushButton#btn_rk4 {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #da3633, stop:1 #f85149);
}

QPushButton#btn_simulacion {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #f778ba, stop:1 #db61a2);
}

QPushButton#btn_pdf {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #7d8590, stop:1 #6e7681);
}

QTextEdit {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 10px;
    color: #e6edf3;
    font-family: 'Consolas', monospace;
    font-size: 12px;
}

QTabWidget::pane {
    border: 1px solid #30363d;
    border-radius: 8px;
    background-color: #161b22;
}

QTabBar::tab {
    background-color: #21262d;
    color: #8b949e;
    padding: 8px 15px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    margin-right: 2px;
    font-size: 11px;
}

QTabBar::tab:selected {
    background-color: #161b22;
    color: #58a6ff;
}

QScrollBar:vertical {
    background-color: #21262d;
    width: 10px;
    border-radius: 5px;
}

QScrollBar::handle:vertical {
    background-color: #484f58;
    border-radius: 5px;
    min-height: 20px;
}

QSplitter::handle {
    background-color: #30363d;
}
"""


class Ui_MainWindow(object):
    """Interfaz compacta para el Solver de EDO"""
    
    def setupUi(self, MainWindow):
        MainWindow.resize(1300, 800)
        MainWindow.setMinimumSize(1100, 700)
        MainWindow.setStyleSheet(DARK_STYLESHEET)
        
        self.centralwidget = QWidget(MainWindow)
        self.main_layout = QVBoxLayout(self.centralwidget)
        self.main_layout.setContentsMargins(15, 10, 15, 10)
        self.main_layout.setSpacing(8)
        
        # ═══════════════════════════════════════════════════════════
        # TÍTULO (más compacto)
        # ═══════════════════════════════════════════════════════════
        titulo = QLabel("🧮 SOLVER DE ECUACIONES DIFERENCIALES")
        titulo.setStyleSheet("font-size: 20px; font-weight: bold; color: #58a6ff; padding: 5px;")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.main_layout.addWidget(titulo)
        
        # ═══════════════════════════════════════════════════════════
        # EDITOR DE ECUACIONES (compacto)
        # ═══════════════════════════════════════════════════════════
        self.equation_editor = EquationEditor()
        self.main_layout.addWidget(self.equation_editor)
        self.txt_ecuacion = self.equation_editor.txt_ecuacion
        
        # ═══════════════════════════════════════════════════════════
        # FILA: PARÁMETROS + BOTONES (todo en una línea)
        # ═══════════════════════════════════════════════════════════
        control_frame = QFrame()
        control_frame.setStyleSheet("""
            QFrame {
                background-color: #161b22;
                border: 1px solid #30363d;
                border-radius: 8px;
                padding: 8px;
            }
        """)
        control_layout = QHBoxLayout(control_frame)
        control_layout.setSpacing(15)
        control_layout.setContentsMargins(12, 8, 12, 8)
        
        # Parámetros compactos
        params = [
            ("t₀", "0", "txt_t0"),
            ("y₀", "1", "txt_y0"),
            ("t_f", "2", "txt_tf"),
            ("h", "0.1", "txt_h"),
        ]
        
        for label_text, default_val, attr_name in params:
            lbl = QLabel(label_text)
            lbl.setStyleSheet("font-weight: bold; color: #58a6ff; font-size: 13px;")
            txt = QLineEdit(default_val)
            txt.setFixedWidth(70)
            txt.setAlignment(Qt.AlignmentFlag.AlignCenter)
            setattr(self, attr_name, txt)
            control_layout.addWidget(lbl)
            control_layout.addWidget(txt)
        
        # Separador visual
        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.VLine)
        sep.setStyleSheet("background-color: #30363d;")
        control_layout.addWidget(sep)
        
        # Botones de métodos
        botones = [
            ("btn_analitico", "📐 Analítica"),
            ("btn_euler", "🔵 Euler"),
            ("btn_heun", "🟡 Heun"),
            ("btn_rk4", "🔴 RK4"),
            ("btn_comparar", "📊 Comparar"),
            ("btn_simulacion", "🎬 Simular"),
            ("btn_pdf", "📄 PDF"),
        ]
        
        for attr_name, text in botones:
            btn = QPushButton(text)
            btn.setObjectName(attr_name)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setMinimumHeight(36)
            setattr(self, attr_name, btn)
            control_layout.addWidget(btn)
        
        self.main_layout.addWidget(control_frame)
        
        # ═══════════════════════════════════════════════════════════
        # ÁREA PRINCIPAL: RESULTADOS + GRÁFICA (más grande)
        # ═══════════════════════════════════════════════════════════
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.setHandleWidth(3)
        
        # Panel izquierdo: Tabs
        panel_izq = QWidget()
        layout_izq = QVBoxLayout(panel_izq)
        layout_izq.setContentsMargins(0, 0, 0, 0)
        
        self.tabs = QTabWidget()
        
        self.txt_teoria = QTextEdit()
        self.txt_teoria.setReadOnly(True)
        self.tabs.addTab(self.txt_teoria, "📚 Teoría")
        
        self.txt_salida = QTextEdit()
        self.txt_salida.setReadOnly(True)
        self.tabs.addTab(self.txt_salida, "📋 Cálculos")
        
        self.txt_tabla = QTextEdit()
        self.txt_tabla.setReadOnly(True)
        self.tabs.addTab(self.txt_tabla, "📊 Tabla")
        
        layout_izq.addWidget(self.tabs)
        
        # Panel derecho: Gráfica
        panel_der = QGroupBox("📈 Gráfica")
        layout_der = QVBoxLayout(panel_der)
        layout_der.setContentsMargins(8, 15, 8, 8)
        
        self.grafica = PlotWidget()
        self.grafica.setMinimumSize(450, 350)
        layout_der.addWidget(self.grafica)
        
        splitter.addWidget(panel_izq)
        splitter.addWidget(panel_der)
        splitter.setSizes([400, 600])
        
        self.main_layout.addWidget(splitter, 1)
        
        MainWindow.setCentralWidget(self.centralwidget)
