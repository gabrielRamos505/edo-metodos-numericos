"""
Módulo de Exportación a PDF Profesional
Genera informes estéticos con diseño de ingeniería
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, 
    Image, PageBreak, HRFlowable
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from datetime import datetime
import os


# Colores profesionales
COLOR_PRIMARIO = colors.HexColor('#1a1a2e')
COLOR_SECUNDARIO = colors.HexColor('#16213e')
COLOR_ACENTO = colors.HexColor('#0f4c75')
COLOR_TEXTO = colors.HexColor('#333333')
COLOR_AZUL = colors.HexColor('#3282b8')
COLOR_VERDE = colors.HexColor('#2ecc71')


def crear_estilos():
    """Crear estilos personalizados para el PDF"""
    styles = getSampleStyleSheet()
    
    # Título principal
    styles.add(ParagraphStyle(
        name='TituloPrincipal',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=COLOR_PRIMARIO,
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    ))
    
    # Subtítulo
    styles.add(ParagraphStyle(
        name='Subtitulo',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=COLOR_ACENTO,
        spaceAfter=15,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    ))
    
    # Sección
    styles.add(ParagraphStyle(
        name='Seccion',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=COLOR_AZUL,
        spaceAfter=10,
        spaceBefore=15,
        fontName='Helvetica-Bold'
    ))
    
    # Texto normal
    styles.add(ParagraphStyle(
        name='TextoNormal',
        parent=styles['Normal'],
        fontSize=11,
        textColor=COLOR_TEXTO,
        spaceAfter=8,
        leading=14
    ))
    
    # Texto código
    styles.add(ParagraphStyle(
        name='Codigo',
        parent=styles['Code'],
        fontSize=10,
        textColor=colors.HexColor('#2c3e50'),
        backColor=colors.HexColor('#f8f9fa'),
        fontName='Courier',
        spaceAfter=8,
        leftIndent=20
    ))
    
    # Pie de página
    styles.add(ParagraphStyle(
        name='PiePagina',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.gray,
        alignment=TA_CENTER
    ))
    
    return styles


def crear_encabezado(styles):
    """Crear encabezado profesional"""
    elementos = []
    
    # Título principal con emoji simulado
    titulo = Paragraph(
        "📊 INFORME DE ECUACIONES DIFERENCIALES",
        styles['TituloPrincipal']
    )
    elementos.append(titulo)
    
    # Subtítulo
    subtitulo = Paragraph(
        "Análisis Numérico - Solución de Problemas de Valor Inicial",
        styles['Subtitulo']
    )
    elementos.append(subtitulo)
    
    # Línea separadora
    elementos.append(HRFlowable(
        width="100%", thickness=2, color=COLOR_AZUL,
        spaceBefore=10, spaceAfter=20
    ))
    
    # Fecha
    fecha = Paragraph(
        f"Generado: {datetime.now().strftime('%d/%m/%Y a las %H:%M')}",
        styles['PiePagina']
    )
    elementos.append(fecha)
    elementos.append(Spacer(1, 20))
    
    return elementos


def crear_seccion_problema(styles, ecuacion, metodo, t0, y0, h, tf):
    """Crear sección con información del problema"""
    elementos = []
    
    elementos.append(Paragraph("📋 DATOS DEL PROBLEMA", styles['Seccion']))
    
    # Tabla de información
    data = [
        ['Parámetro', 'Valor'],
        ['Ecuación Diferencial', f"y' = {ecuacion}"],
        ['Método de Solución', metodo],
        ['Condición Inicial', f"y({t0}) = {y0}"],
        ['Paso h', str(h)],
        ['Intervalo', f"[{t0}, {tf}]"],
    ]
    
    tabla = Table(data, colWidths=[6*cm, 10*cm])
    tabla.setStyle(TableStyle([
        # Encabezado
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_ACENTO),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        
        # Cuerpo
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f8f9fa')),
        ('TEXTCOLOR', (0, 1), (-1, -1), COLOR_TEXTO),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 1), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 11),
        
        # Bordes
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#dee2e6')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
        
        # Padding
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
    ]))
    
    elementos.append(tabla)
    elementos.append(Spacer(1, 20))
    
    return elementos


def crear_seccion_grafica(styles, ruta_grafica):
    """Crear sección con la gráfica"""
    elementos = []
    
    elementos.append(Paragraph("📈 VISUALIZACIÓN GRÁFICA", styles['Seccion']))
    
    if ruta_grafica and os.path.exists(ruta_grafica):
        img = Image(ruta_grafica, width=16*cm, height=9*cm)
        elementos.append(img)
    else:
        elementos.append(Paragraph(
            "(Gráfica no disponible)", 
            styles['TextoNormal']
        ))
    
    elementos.append(Spacer(1, 20))
    
    return elementos


def crear_seccion_tabla(styles, datos):
    """Crear sección con tabla de valores"""
    elementos = []
    
    elementos.append(Paragraph("📊 TABLA DE RESULTADOS", styles['Seccion']))
    
    # Preparar datos
    header = ['Paso', 't', 'y(t)']
    rows = [header]
    
    for i, (t, y) in enumerate(datos):
        rows.append([str(i), f"{t:.6f}", f"{y:.8f}"])
    
    # Crear tabla
    tabla = Table(rows, colWidths=[2*cm, 4*cm, 6*cm])
    tabla.setStyle(TableStyle([
        # Encabezado
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_AZUL),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        
        # Cuerpo
        ('FONTNAME', (0, 1), (-1, -1), 'Courier'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ALIGN', (0, 1), (-1, -1), 'CENTER'),
        
        # Colores alternados
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), 
         [colors.white, colors.HexColor('#f0f4f8')]),
        
        # Bordes
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dee2e6')),
        
        # Padding
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    
    elementos.append(tabla)
    elementos.append(Spacer(1, 20))
    
    return elementos


def crear_pie_pagina(canvas, doc, autor="Solver EDO - Métodos Numéricos"):
    """Agregar pie de página a cada página"""
    canvas.saveState()
    
    # Línea
    canvas.setStrokeColor(COLOR_AZUL)
    canvas.setLineWidth(1)
    canvas.line(2*cm, 1.5*cm, A4[0] - 2*cm, 1.5*cm)
    
    # Texto
    canvas.setFont('Helvetica', 9)
    canvas.setFillColor(colors.gray)
    
    # Autor
    canvas.drawString(2*cm, 1*cm, f"📝 {autor}")
    
    # Número de página
    pagina = f"Página {doc.page}"
    canvas.drawRightString(A4[0] - 2*cm, 1*cm, pagina)
    
    canvas.restoreState()


def exportar_pdf(nombre_archivo, ecuacion, metodo, t0, y0, h, tf, datos, 
                 ruta_grafica=None, autor="Solver EDO"):
    """
    Exporta los resultados a un PDF profesional.
    
    Args:
        nombre_archivo: Ruta del archivo PDF a crear
        ecuacion: String de la ecuación diferencial
        metodo: Nombre del método usado
        t0, y0: Condición inicial
        h: Tamaño del paso
        tf: Tiempo final
        datos: Lista de tuplas (t, y)
        ruta_grafica: Ruta a la imagen de la gráfica (opcional)
        autor: Nombre del autor para el pie de página
    
    Returns:
        str: Ruta del archivo creado
    """
    
    # Crear documento
    doc = SimpleDocTemplate(
        nombre_archivo,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2.5*cm
    )
    
    # Obtener estilos
    styles = crear_estilos()
    
    # Construir contenido
    elementos = []
    
    # Encabezado
    elementos.extend(crear_encabezado(styles))
    
    # Información del problema
    elementos.extend(crear_seccion_problema(
        styles, ecuacion, metodo, t0, y0, h, tf
    ))
    
    # Gráfica
    elementos.extend(crear_seccion_grafica(styles, ruta_grafica))
    
    # Salto de página si hay muchos datos
    if len(datos) > 15:
        elementos.append(PageBreak())
    
    # Tabla de valores
    elementos.extend(crear_seccion_tabla(styles, datos))
    
    # Generar PDF
    doc.build(
        elementos,
        onFirstPage=lambda c, d: crear_pie_pagina(c, d, autor),
        onLaterPages=lambda c, d: crear_pie_pagina(c, d, autor)
    )
    
    return nombre_archivo


# Función helper para exportación rápida
def exportar_rapido(datos, ecuacion, metodo, filepath="resultado_edo.pdf"):
    """Exportación rápida con valores por defecto"""
    return exportar_pdf(
        nombre_archivo=filepath,
        ecuacion=ecuacion,
        metodo=metodo,
        t0=datos[0][0] if datos else 0,
        y0=datos[0][1] if datos else 1,
        h=datos[1][0] - datos[0][0] if len(datos) > 1 else 0.1,
        tf=datos[-1][0] if datos else 1,
        datos=datos,
        ruta_grafica=None
    )
