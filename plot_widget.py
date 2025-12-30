"""
Widget de Gráfica Profesional e Intuitivo para el Solver de EDO
Diseño claro con anotaciones explicativas
"""

import numpy as np
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as Canvas
from matplotlib.figure import Figure
from matplotlib.animation import FuncAnimation
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import matplotlib.patches as mpatches


class PlotWidget(Canvas):
    """
    Widget de Matplotlib embebido con visualización intuitiva:
    - Tema oscuro profesional con colores claros
    - Anotaciones explicativas en cada punto
    - Títulos descriptivos
    - Leyendas claras
    - Animación educativa paso a paso
    """
    
    # Colores vibrantes y claros para mejor visualización
    COLORS = {
        'Analítica': '#ff79c6',    # Rosa brillante
        'Euler': '#8be9fd',         # Cyan brillante
        'Heun': '#ffb86c',          # Naranja brillante
        'RK4': '#ff5555',           # Rojo brillante
        'default': '#50fa7b'        # Verde brillante
    }
    
    def __init__(self, parent=None, width=8, height=5, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.fig.set_facecolor('#1a1b26')
        self.ax = self.fig.add_subplot(111)
        self._apply_dark_style()
        
        super().__init__(self.fig)
        self.setParent(parent)
        
        self.anim = None
        self._lines = {}
    
    def _apply_dark_style(self):
        """Aplicar estilo oscuro con mejor contraste"""
        self.ax.set_facecolor('#1a1b26')
        
        # Colores de ejes más visibles
        for spine in self.ax.spines.values():
            spine.set_color('#565f89')
            spine.set_linewidth(1.5)
        
        # Ticks más visibles
        self.ax.tick_params(colors='#a9b1d6', which='both', labelsize=11)
        
        # Etiquetas claras
        self.ax.set_xlabel('Tiempo (t)', color='#7aa2f7', fontsize=13, fontweight='bold')
        self.ax.set_ylabel('Solución y(t)', color='#7aa2f7', fontsize=13, fontweight='bold')
        
        # Grid más visible
        self.ax.grid(True, linestyle='-', alpha=0.3, color='#565f89', linewidth=0.8)
        self.ax.set_axisbelow(True)
    
    def plot(self, t, y, label="", color=None, show_points=True, annotate=True):
        """
        Graficar una serie con visualización clara.
        
        Args:
            t: Valores de tiempo
            y: Valores de y(t)
            label: Etiqueta para la leyenda
            color: Color de la línea
            show_points: Mostrar marcadores en cada punto
            annotate: Mostrar anotaciones en puntos clave
        """
        if color is None:
            color = self.COLORS.get(label, self.COLORS['default'])
        
        # Línea principal gruesa
        marker = 'o' if show_points else None
        line, = self.ax.plot(
            t, y,
            marker=marker,
            linestyle='-',
            linewidth=3,
            markersize=8,
            markerfacecolor='white',
            markeredgecolor=color,
            markeredgewidth=2,
            label=label,
            color=color,
            alpha=0.95,
            zorder=5
        )
        self._lines[label] = line
        
        # Anotar punto inicial y final
        if annotate and len(t) > 1:
            # Punto inicial
            self.ax.annotate(
                f'Inicio\ny({t[0]:.1f}) = {y[0]:.2f}',
                xy=(t[0], y[0]),
                xytext=(15, 25),
                textcoords='offset points',
                fontsize=10,
                color='#9ece6a',
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='#1a1b26', 
                         edgecolor='#9ece6a', alpha=0.9),
                arrowprops=dict(arrowstyle='->', color='#9ece6a', lw=1.5),
                zorder=10
            )
            
            # Punto final
            self.ax.annotate(
                f'Final\ny({t[-1]:.1f}) = {y[-1]:.2f}',
                xy=(t[-1], y[-1]),
                xytext=(15, -35),
                textcoords='offset points',
                fontsize=10,
                color='#f7768e',
                fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='#1a1b26',
                         edgecolor='#f7768e', alpha=0.9),
                arrowprops=dict(arrowstyle='->', color='#f7768e', lw=1.5),
                zorder=10
            )
        
        # Leyenda clara
        legend = self.ax.legend(
            loc='upper right',
            fontsize=11,
            facecolor='#1a1b26',
            edgecolor='#565f89',
            labelcolor='#a9b1d6',
            framealpha=0.95
        )
        
        # Título descriptivo
        self.ax.set_title(
            f'📈 Solución de la EDO - Método {label}',
            color='#7aa2f7',
            fontsize=15,
            fontweight='bold',
            pad=15
        )
        
        self.fig.tight_layout()
        self.draw()
    
    def plot_multiple(self, data_dict):
        """
        Graficar comparación de métodos con visualización clara.
        """
        self.clear()
        
        markers = ['o', 's', '^', 'D']
        linestyles = ['-', '--', '-.', ':']
        
        for i, (method, (t, y)) in enumerate(data_dict.items()):
            color = self.COLORS.get(method, self.COLORS['default'])
            marker = markers[i % len(markers)]
            
            self.ax.plot(
                t, y,
                marker=marker,
                linestyle='-',
                linewidth=2.5,
                markersize=6,
                markerfacecolor='white',
                markeredgecolor=color,
                markeredgewidth=1.5,
                label=method,
                color=color,
                alpha=0.9,
                zorder=5-i
            )
        
        # Leyenda clara
        legend = self.ax.legend(
            loc='upper left',
            fontsize=11,
            facecolor='#1a1b26',
            edgecolor='#565f89',
            labelcolor='#a9b1d6',
            framealpha=0.95,
            title='Métodos',
            title_fontsize=12
        )
        legend.get_title().set_color('#7aa2f7')
        
        # Título
        self.ax.set_title(
            '📊 Comparación de Métodos Numéricos',
            color='#7aa2f7',
            fontsize=15,
            fontweight='bold',
            pad=15
        )
        
        # Añadir nota explicativa
        self.ax.text(
            0.02, 0.02,
            '💡 Las líneas más cercanas indican mayor precisión',
            transform=self.ax.transAxes,
            fontsize=9,
            color='#565f89',
            style='italic',
            verticalalignment='bottom'
        )
        
        self.fig.tight_layout()
        self.draw()
    
    def animate_build(self, t_vals, y_vals, label="Simulación", interval=500, callback=None):
        """
        Animación educativa paso a paso con explicaciones visuales.
        """
        self.clear()
        
        color = self.COLORS.get(label, self.COLORS['default'])
        
        # Configurar límites con margen
        t_min, t_max = min(t_vals), max(t_vals)
        y_min, y_max = min(y_vals), max(y_vals)
        y_padding = (y_max - y_min) * 0.2 or 0.5
        t_padding = (t_max - t_min) * 0.1
        
        self.ax.set_xlim(t_min - t_padding, t_max + t_padding)
        self.ax.set_ylim(y_min - y_padding, y_max + y_padding)
        
        # Título animado
        self.title = self.ax.set_title(
            f'🎬 Simulación: {label} - Esperando...',
            color='#bb9af7',
            fontsize=14,
            fontweight='bold',
            pad=15
        )
        
        # Línea de trayectoria
        self.line, = self.ax.plot([], [], '-', color=color, linewidth=2.5,
                                   alpha=0.7, label='Trayectoria')
        
        # Puntos calculados
        self.points, = self.ax.plot([], [], 'o', color='white',
                                     markeredgecolor=color, markeredgewidth=2,
                                     markersize=10, label='Puntos calculados')
        
        # Punto actual (más grande y brillante)
        self.current_point, = self.ax.plot([], [], 'o', color=color,
                                            markersize=15, alpha=1,
                                            markeredgecolor='white',
                                            markeredgewidth=2,
                                            label='Punto actual')
        
        # Caja de información
        self.info_box = self.ax.text(
            0.02, 0.98, '',
            transform=self.ax.transAxes,
            fontsize=12,
            verticalalignment='top',
            fontfamily='monospace',
            color='#a9b1d6',
            bbox=dict(
                boxstyle='round,pad=0.5',
                facecolor='#1a1b26',
                edgecolor='#7aa2f7',
                alpha=0.95,
                linewidth=2
            )
        )
        
        # Indicador de progreso
        self.progress_text = self.ax.text(
            0.98, 0.02, '',
            transform=self.ax.transAxes,
            fontsize=10,
            horizontalalignment='right',
            verticalalignment='bottom',
            color='#565f89'
        )
        
        self.ax.legend(loc='upper right', fontsize=10, 
                       facecolor='#1a1b26', edgecolor='#565f89',
                       labelcolor='#a9b1d6')
        
        def init():
            self.line.set_data([], [])
            self.points.set_data([], [])
            self.current_point.set_data([], [])
            self.info_box.set_text('')
            self.progress_text.set_text('')
            return self.line, self.points, self.current_point, self.info_box, self.progress_text
        
        def update(frame):
            # Actualizar trayectoria
            self.line.set_data(t_vals[:frame+1], y_vals[:frame+1])
            
            # Actualizar puntos
            self.points.set_data(t_vals[:frame+1], y_vals[:frame+1])
            
            # Actualizar punto actual
            self.current_point.set_data([t_vals[frame]], [y_vals[frame]])
            
            # Actualizar título
            self.title.set_text(f'🎬 Simulación: {label} - Paso {frame}/{len(t_vals)-1}')
            
            # Actualizar información
            delta_y = y_vals[frame] - y_vals[frame-1] if frame > 0 else 0
            self.info_box.set_text(
                f'📍 PASO ACTUAL: {frame}\n'
                f'━━━━━━━━━━━━━━━━━\n'
                f'  t = {t_vals[frame]:.4f}\n'
                f'  y = {y_vals[frame]:.6f}\n'
                f'  Δy = {delta_y:+.6f}'
            )
            
            # Actualizar progreso
            progress = (frame + 1) / len(t_vals) * 100
            self.progress_text.set_text(f'Progreso: {progress:.0f}%')
            
            if callback:
                callback(frame, t_vals[frame], y_vals[frame])
            
            return self.line, self.points, self.current_point, self.info_box, self.progress_text, self.title
        
        # Detener animación anterior
        if self.anim is not None:
            self.anim.event_source.stop()
        
        self.anim = FuncAnimation(
            self.fig, update, init_func=init,
            frames=len(t_vals), interval=interval,
            blit=False, repeat=False
        )
        
        self.draw()
        return self.anim
    
    def clear(self):
        """Limpiar el gráfico"""
        if self.anim is not None:
            try:
                self.anim.event_source.stop()
            except:
                pass
            self.anim = None
        
        self.ax.clear()
        self._apply_dark_style()
        self._lines = {}
        self.draw()
    
    def save_to_png(self, filepath, dpi=150):
        """Guardar gráfica como PNG"""
        self.fig.savefig(
            filepath,
            dpi=dpi,
            facecolor=self.fig.get_facecolor(),
            edgecolor='none',
            bbox_inches='tight',
            pad_inches=0.2
        )
        return filepath
