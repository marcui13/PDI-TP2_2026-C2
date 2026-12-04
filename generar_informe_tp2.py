#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================================================
GENERADOR DEL INFORME ACADÉMICO FORMAL EN PDF - TRABAJO PRÁCTICO N° 2 (PDI)
===============================================================================
Materia: Procesamiento de Imágenes I (TUIA - FCEIA - UNR)
Año: 2026 - 2° Semestre

Genera el documento formal `Informe_TP2_PDI.pdf` con el mismo formato
académico ReportLab que el TP1: diseño A4, encabezados y pies numerados,
tipografía Helvetica, tablas con estilo institucional, figuras proporcionales
sin deformación, desarrollo teórico y conclusiones.

Autor:
    - Agustín Marquardt
===============================================================================
"""

import os
from PIL import Image as PILImage

from reportlab import rl_config
rl_config.useA85 = 0

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.pdfgen import canvas


base_dir = os.path.dirname(os.path.abspath(__file__))
dir_p1 = os.path.join(base_dir, "resultados_problema1")
dir_p2 = os.path.join(base_dir, "resultados_problema2")
pdf_out_tp2 = os.path.join(base_dir, "Informe_TP2_PDI.pdf")


def load_proportional_image(path, target_width=460, max_height=None):
    """
    Carga una imagen y calcula su altura exacta respetando rigurosamente
    su relación de aspecto original para evitar cualquier deformación visual.
    """
    if not os.path.exists(path):
        return None
    with PILImage.open(path) as im:
        w, h = im.size
    target_height = target_width * (h / w)
    if max_height is not None and target_height > max_height:
        target_height = max_height
        target_width = target_height * (w / h)
    return Image(path, width=target_width, height=target_height)


class AcademicNumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        w, h = A4
        margin_x = 42

        # Encabezado superior (solo a partir de la página 2)
        if self._pageNumber > 1:
            self.saveState()
            self.setFont("Helvetica-Bold", 7.5)
            self.setFillColor(colors.HexColor("#334155"))
            self.drawString(margin_x, h - 28, "TUIA — FCEIA — UNR | Procesamiento de Imágenes I (2026)")
            self.setFont("Helvetica-Oblique", 7.5)
            self.drawRightString(w - margin_x, h - 28, "Trabajo Práctico N° 2 — Informe Técnico Final")
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(margin_x, h - 32, w - margin_x, h - 32)
            self.restoreState()

        # Pie de página (todas las páginas)
        self.saveState()
        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#64748b"))
        self.drawString(margin_x, 26, "Agustín Marquardt")
        page_str = f"Página {self._pageNumber} de {page_count}"
        self.drawRightString(w - margin_x, 26, page_str)
        self.setStrokeColor(colors.HexColor("#e2e8f0"))
        self.setLineWidth(0.5)
        self.line(margin_x, 34, w - margin_x, 34)
        self.restoreState()


def compilar_informe_completo(output_pdf):
    doc = SimpleDocTemplate(
        output_pdf,
        pagesize=A4,
        leftMargin=42,
        rightMargin=42,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    c_primary = colors.HexColor("#0f172a")
    c_accent = colors.HexColor("#1d4ed8")
    c_text = colors.HexColor("#1e293b")
    c_caption = colors.HexColor("#475569")
    c_border = colors.HexColor("#e2e8f0")

    title_style = ParagraphStyle(
        'AcademicTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13.5,
        leading=16.5,
        alignment=TA_CENTER,
        textColor=c_primary,
        spaceAfter=3
    )

    subtitle_style = ParagraphStyle(
        'AcademicSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12.5,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#334155"),
        spaceAfter=5
    )

    meta_style = ParagraphStyle(
        'AcademicMeta',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.0,
        leading=11.0,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#475569"),
        spaceAfter=6
    )

    h1_style = ParagraphStyle(
        'AcademicH1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.2,
        leading=13.0,
        textColor=c_primary,
        spaceBefore=7,
        spaceAfter=2,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'AcademicH2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.8,
        leading=11.5,
        textColor=c_accent,
        spaceBefore=5,
        spaceAfter=2,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'AcademicBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.3,
        leading=11.2,
        alignment=TA_JUSTIFY,
        textColor=c_text,
        spaceAfter=3.5
    )

    bullet_style = ParagraphStyle(
        'AcademicBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.1,
        leading=11.0,
        alignment=TA_LEFT,
        leftIndent=10,
        textColor=c_text,
        spaceAfter=2.0
    )

    formula_style = ParagraphStyle(
        'AcademicFormula',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.4,
        leading=11.5,
        alignment=TA_CENTER,
        textColor=c_accent,
        spaceBefore=2.0,
        spaceAfter=4.0
    )

    caption_style = ParagraphStyle(
        'AcademicCaption',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.4,
        leading=11.0,
        alignment=TA_CENTER,
        textColor=c_caption,
        spaceBefore=3.0,
        spaceAfter=4.5
    )

    story = []

    # =========================================================================
    # PÁGINA 1: PORTADA, INTRODUCCIÓN Y PROBLEMA 1 (PUNTO A)
    # =========================================================================
    story.append(Paragraph(
        "Segmentación Morfológica, Reconstrucción Geodésica y Clasificación por Descriptores Regionales",
        title_style
    ))
    story.append(Paragraph("Trabajo Práctico N° 2 — Procesamiento de Imágenes I (IA 4.4)", subtitle_style))
    story.append(Paragraph(
        "<b>Autor:</b> Agustín Marquardt<br/>"
        "<b>Institución:</b> Tecnicatura Universitaria en Inteligencia Artificial (TUIA) — FCEIA — Universidad Nacional de Rosario<br/>"
        "<b>Ciclo Lectivo:</b> Año 2026 — 2° Semestre",
        meta_style
    ))
    story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#94a3b8"), spaceBefore=0, spaceAfter=5))

    story.append(Paragraph("1. Introducción General y Objetivos", h1_style))
    story.append(Paragraph(
        "El presente informe documenta la resolución integral del Trabajo Práctico N° 2 de Procesamiento de Imágenes I. "
        "El desarrollo aborda dos problemas de visión artificial clásica mediante el empleo exclusivo de Python, NumPy y OpenCV, "
        "aplicando los fundamentos de las Unidades 1 a 7 sin recurrir a modelos de aprendizaje automático ni redes neuronales:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Problema 1 (Detección y Clasificación de Monedas y Dados):</b> Segmentación automática sobre fondo con iluminación no uniforme "
        "(<code>monedas.jpg</code>), discriminación geométrica por Factor de Forma, conteo monetario por área y lectura de la cara superior de cada dado.<br/>"
        "• <b>Problema 2 (Detección Automática de Patentes y Segmentación de Caracteres):</b> Localización de patentes argentinas en 12 escenas "
        "vehiculares (<code>img01.png</code> a <code>img12.png</code>) mediante transformada Top-Hat y reglas geométricas, seguida de la segmentación individual de sus 6 caracteres.",
        bullet_style
    ))

    story.append(Paragraph("2. Problema 1: Detección y Clasificación de Monedas y Dados", h1_style))
    story.append(Paragraph("2.1. Análisis de Problemáticas y Falla de Umbralización Global", h2_style))
    story.append(Paragraph(
        "La escena <code>monedas.jpg</code> (3871 × 2681 px) contiene 19 objetos apoyados sobre una superficie gris oscura cuya iluminación "
        "presenta un severo gradiente espacial de baja frecuencia: la intensidad media del fondo crece desde I ≈ 60 en el extremo izquierdo hasta "
        "I ≈ 185 en el extremo derecho. Al aplicar umbralización global directa como Otsu (Unidad 3, T = 115), la mitad derecha del fondo supera el "
        "umbral y se fusiona con los objetos, mientras que el núcleo oscuro de las monedas bimetálicas y los puntos negros de los dados generan "
        "perforaciones internas. Adicionalmente, la toma oblicua hace visibles los puntos de las caras laterales del Dado #1, exigiendo un criterio "
        "geométrico riguroso para aislar únicamente su cara superior.",
        body_style
    ))

    story.append(Paragraph("2.2. Punto A — Segmentación Automática sobre Fondo No Uniforme", h2_style))
    story.append(Paragraph(
        "Dado que la variación lumínica del fondo b(x, y) es suave, su derivada espacial es despreciable (‖∇b(x, y)‖ ≈ 0), mientras que los "
        "contornos de monedas y dados presentan transiciones abruptas. La tubería implementada en <code>problema1_monedas_y_dados.py</code> consta de cinco etapas:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Etapa 1 (Filtrado Espacial No Lineal — U2):</b> Conversión a grises y filtro de mediana 11×11 (<code>cv2.medianBlur</code>) para atenuar la rugosidad del tablero sin difuminar bordes.<br/>"
        "• <b>Etapa 2 (Operador Diferencial de Sobel — U3):</b> Magnitud exacta del gradiente ‖G‖ = √(G<sub>x</sub>² + G<sub>y</sub>²) con kernels 3×3 (<code>cv2.Sobel</code>), anulando el sesgo de iluminación.<br/>"
        "• <b>Etapa 3 (Umbralado Estadístico Dinámico — U3):</b> Como el histograma de <code>grad_u8</code> es fuertemente asimétrico a la derecha (Otsu falla en T = 65), se barre k ∈ [0.5, 1.5] para T = round(μ + k·σ), eligiendo k = 0.9 (T = 20.0) que maximiza objetos cerrados válidos.<br/>"
        "• <b>Etapa 4 (Clausura + Reconstrucción Geodésica — U6):</b> Clausura con elipse 15×15, rellenado geodésico de huecos (<code>imfillhole</code>) y apertura 31×31.<br/>"
        "• <b>Etapa 5 (Separación Moneda vs. Dado por Factor de Forma — U7):</b> Filtro de área mínima dinámica (0.14% de H×W ≈ 14.529 px²) y cálculo de F<sub>p</sub> = Área/Perímetro² y ρ = 4πF<sub>p</sub>. Un círculo perfecto cumple ρ = 1.00 (F<sub>p</sub> = 0.0796) y un cuadrado ρ = 0.785 (F<sub>p</sub> = 0.0625). Con el umbral de cátedra RHO_TH = 0.80, se separan con 100% de exactitud las <b>17 Monedas</b> (ρ ∈ [0.8056, 0.8904]) de los <b>2 Dados</b> (ρ = 0.7742 y ρ = 0.6590).",
        bullet_style
    ))

    img_p1a_hist = load_proportional_image(os.path.join(dir_p1, "p1_puntoA_histograma_y_umbrales.png"), target_width=345)
    if img_p1a_hist is not None:
        story.append(img_p1a_hist)
        story.append(Paragraph(
            "Figura 1: Histograma logarítmico de grad_u8, barrido dinámico de k y comparación visual entre umbral menor (k = 0.2), óptimo (k = 0.9) y mayor (k = 2.5).",
            caption_style
        ))

    # =========================================================================
    # PÁGINA 2: PROBLEMA 1 — ETAPAS DE SEGMENTACIÓN (2 COLS x 4 FILAS)
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("2.2.1. Visualización Detallada de las 8 Etapas de Segmentación (Punto A)", h2_style))
    img_p1a_etapas = load_proportional_image(
        os.path.join(dir_p1, "p1_puntoA_etapas_segmentacion.png"),
        target_width=450,
        max_height=665
    )
    if img_p1a_etapas is not None:
        story.append(img_p1a_etapas)
        story.append(Paragraph(
            "Figura 2: Evolución paso a paso del preprocesamiento, gradiente de Sobel, umbralado dinámico, morfología (imfillhole) y segmentación de las 17 monedas y 2 dados.",
            caption_style
        ))

    # =========================================================================
    # PÁGINA 3: PROBLEMA 1 — PUNTO B (CLASIFICACIÓN DE MONEDAS Y TABLA 1)
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("2.3. Punto B — Clasificación Granulométrica y Conteo Automático de Monedas", h1_style))
    story.append(Paragraph(
        "Una vez aisladas las 17 regiones circulares (ρ &gt; 0.80), se clasifican automáticamente los tres tipos de monedas presentes: "
        "10 Centavos, 1 Peso (bimetálica) y 50 Centavos. Al encontrarse la cámara a distancia fija del plano de apoyo, el descriptor de Área "
        "(<code>cv2.contourArea</code>, Unidad 7) es directamente proporcional al cuadrado del diámetro físico. Ordenando las áreas de las 17 monedas "
        "y detectando los dos mayores saltos inter-clase consecutivos (máxima separación en 1D), se ubican automáticamente los umbrales en "
        "U<sub>1</sub> = 79.744 px² y U<sub>2</sub> = 102.381 px²:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Clase 1 — 10 Centavos (Área &lt; 79.744 px²):</b> 9 unidades (rango: [62.612 – 67.606] px²) → Subtotal: $0.90.<br/>"
        "• <b>Clase 2 — 1 Peso (79.744 ≤ Área &lt; 102.381 px²):</b> 5 unidades (rango: [91.882 – 97.154] px²) → Subtotal: $5.00.<br/>"
        "• <b>Clase 3 — 50 Centavos (Área ≥ 102.381 px²):</b> 3 unidades (rango: [107.607 – 110.049] px²) → Subtotal: $1.50.<br/>"
        "• <b>Resultado Global del Conteo Automático (Punto B):</b> 17 monedas clasificadas sin solapamiento entre clases, acumulando un monto total de <b>$7.40</b>.",
        bullet_style
    ))

    img_p1b = load_proportional_image(os.path.join(dir_p1, "p1_puntoB_clasificacion_monedas.png"), target_width=455)
    if img_p1b is not None:
        story.append(img_p1b)
        story.append(Paragraph(
            "Figura 3: Izquierda: mapa de clasificación y conteo por denominación. Derecha: espacio de descriptores Área vs. Circularidad (ρ).",
            caption_style
        ))

    data_t1 = [
        ["ID", "Tipo (Pto. A)", "Clase / Valor (Ptos. B–C)", "Área [px²]", "Perím. [px]", "Fp = A/P²", "1 / Fp", "ρ = 4πFp", "Centroide (x, y)"],
        ["1", "Moneda", "10 Centavos ($0.10)", "62,612.0", "988.3", "0.0641", "15.60", "0.8056", "(1697.2, 1679.2)"],
        ["2", "Moneda", "10 Centavos ($0.10)", "63,301.0", "968.5", "0.0675", "14.82", "0.8481", "(1989.0, 1350.2)"],
        ["3", "Moneda", "10 Centavos ($0.10)", "63,851.5", "956.2", "0.0698", "14.32", "0.8775", "(875.3, 1045.3)"],
        ["4", "Moneda", "10 Centavos ($0.10)", "64,122.5", "951.3", "0.0709", "14.11", "0.8904", "(1073.5, 1881.5)"],
        ["5", "Moneda", "10 Centavos ($0.10)", "64,149.0", "966.8", "0.0686", "14.57", "0.8624", "(1615.1, 677.2)"],
        ["6", "Moneda", "10 Centavos ($0.10)", "64,637.0", "978.6", "0.0675", "14.82", "0.8482", "(2061.7, 1901.5)"],
        ["7", "Moneda", "10 Centavos ($0.10)", "64,990.0", "970.6", "0.0690", "14.50", "0.8669", "(3086.1, 803.5)"],
        ["8", "Moneda", "10 Centavos ($0.10)", "66,270.5", "973.6", "0.0699", "14.30", "0.8786", "(3371.0, 1324.3)"],
        ["9", "Dado (#2)", "Cara Superior = 3", "66,616.5", "1127.0", "0.0524", "19.07", "0.6590", "(2856.5, 1159.2)"],
        ["10", "Moneda", "10 Centavos ($0.10)", "67,606.0", "986.6", "0.0695", "14.40", "0.8727", "(2996.7, 1719.5)"],
        ["11", "Dado (#1)", "Cara Superior = 5", "74,461.5", "1099.4", "0.0616", "16.23", "0.7742", "(1047.1, 490.9)"],
        ["12", "Moneda", "1 Peso ($1.00)", "91,881.5", "1153.4", "0.0691", "14.48", "0.8679", "(1544.3, 2111.6)"],
        ["13", "Moneda", "1 Peso ($1.00)", "93,405.5", "1168.9", "0.0684", "14.63", "0.8591", "(2071.7, 1019.2)"],
        ["14", "Moneda", "1 Peso ($1.00)", "93,630.0", "1192.8", "0.0658", "15.20", "0.8270", "(635.0, 1333.1)"],
        ["15", "Moneda", "1 Peso ($1.00)", "95,154.5", "1182.2", "0.0681", "14.69", "0.8556", "(2549.5, 910.9)"],
        ["16", "Moneda", "1 Peso ($1.00)", "97,154.5", "1190.1", "0.0686", "14.58", "0.8620", "(2803.8, 2087.6)"],
        ["17", "Moneda", "50 Centavos ($0.50)", "107,607.0", "1243.9", "0.0695", "14.38", "0.8739", "(1373.2, 1179.1)"],
        ["18", "Moneda", "50 Centavos ($0.50)", "109,558.5", "1270.4", "0.0679", "14.73", "0.8530", "(2411.5, 1580.7)"],
        ["19", "Moneda", "50 Centavos ($0.50)", "110,049.0", "1260.5", "0.0693", "14.44", "0.8703", "(2166.9, 567.4)"],
    ]
    t1 = Table(data_t1, colWidths=[24, 54, 102, 52, 52, 46, 38, 52, 90])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
        ('TEXTCOLOR', (0, 0), (-1, 0), c_primary),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 7.0),
        ('LEADING', (0, 0), (-1, -1), 8.6),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (2, 1), (2, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LINEABOVE', (0, 0), (-1, 0), 1.0, colors.HexColor("#334155")),
        ('LINEBELOW', (0, 0), (-1, 0), 0.6, colors.HexColor("#334155")),
        ('LINEBELOW', (0, -1), (-1, -1), 1.0, colors.HexColor("#334155")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5),
        ('TOPPADDING', (0, 0), (-1, -1), 1.5),
    ]))
    story.append(t1)
    story.append(Paragraph(
        "Tabla 1: Descriptores geométricos (Área, Perímetro, Factor de Forma Fp, 1/Fp y Circularidad ρ) de los 19 objetos segmentados.",
        caption_style
    ))

    # =========================================================================
    # PÁGINA 4: PROBLEMA 1 (PUNTO C) Y PROBLEMA 2 (PLANTEO Y PUNTO A)
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("2.4. Punto C — Determinación del Valor de la Cara Superior de Cada Dado", h1_style))
    story.append(Paragraph(
        "Para determinar automáticamente el valor representado únicamente por la cara superior de cada dado y descartar los puntos visibles "
        "en las caras laterales inclinadas, cada región clasificada como Dado en el Punto A (ρ ≤ 0.80) se recorta según su caja contenedora "
        "y se procesa mediante cuatro etapas morfológicas y geométricas (Unidades 3, 6 y 7):",
        body_style
    ))
    story.append(Paragraph(
        "1. <b>Umbralado Inverso (T = 90, <code>THRESH_BINARY_INV</code>):</b> Activa los puntos negros del dado y el fondo oscuro exterior que rodea al cubo blanco.<br/>"
        "2. <b>Limpieza de Borde por Reconstrucción Morfológica (<code>imclearborder</code>, Unidad 6):</b> Reconstruye desde el marco del recorte y elimina exactamente el fondo exterior.<br/>"
        "3. <b>Clausura (Elipse 9×9) + Apertura (Elipse 5×5):</b> Rellena brillos especulares dentro de las cavidades negras de los puntos y suprime ruido aislado.<br/>"
        "4. <b>Discriminación Cara Superior vs. Caras Laterales por Factor de Forma (ρ = 4πA/P²):</b> La cara superior es paralela al plano de la cámara, "
        "por lo que sus puntos proyectan círculos casi perfectos (ρ ∈ [0.871, 0.900] &gt; 0.80, área ≈ 1950 px²), mientras que las caras laterales forman un ángulo oblicuo "
        "y proyectan elipses elongadas (ρ ∈ [0.550, 0.590] ≤ 0.80, área ≈ 630 px²). El umbral RHO_TH = 0.80 contabiliza exactamente: "
        "<b>Dado #1 (izquierda) = 5</b> (descartando 3 puntos laterales) y <b>Dado #2 (derecha) = 3</b> (<b>Suma Total de Dados = 8</b>).",
        bullet_style
    ))

    img_p1c = load_proportional_image(os.path.join(dir_p1, "p1_puntoC_analisis_dados.png"), target_width=460)
    if img_p1c is not None:
        story.append(img_p1c)
        story.append(Paragraph(
            "Figura 4: Etapas de aislamiento (umbralado inverso, imclearborder, clausura + apertura) y filtrado por Factor de Forma de la cara superior de cada dado.",
            caption_style
        ))

    story.append(Paragraph("3. Problema 2: Detección Automática de Patentes y Segmentación de Caracteres", h1_style))
    story.append(Paragraph("3.1. Análisis de Problemáticas y Desafíos de Escena", h2_style))
    story.append(Paragraph(
        "El conjunto de prueba (<code>img01.png</code> a <code>img12.png</code>, 640 × 360 px) comprende 12 escenas vehiculares reales tomadas "
        "con variaciones pronunciadas de distancia (caracteres entre 11 px y 21 px de altura), ángulos de guiñada e inclinación en el plano, "
        "iluminación diurna no uniforme, reflejos solares sobre paragolpes cromados, texturas repetitivas de adoquines y rejillas de radiador, "
        "y el marco blanco perimetral característico de las patentes argentinas.",
        body_style
    ))

    story.append(Paragraph("3.2. Punto A — Detección Automática y Segmentación de la Patente", h2_style))
    story.append(Paragraph(
        "Las patentes del conjunto presentan 6 caracteres alfanuméricos blancos sobre fondo negro. Para resaltar simultáneamente los trazos "
        "brillantes y suprimir las grandes estructuras claras del vehículo y la calzada, se aplica la Transformada Top-Hat en niveles de gris (Unidad 6):",
        body_style
    ))
    story.append(Paragraph(
        "I<sub>tophat</sub>(x, y) = I(x, y) − (I ○ B)(x, y),   con Elemento Estructurante Rectangular B de 21 × 9 píxeles.",
        formula_style
    ))
    story.append(Paragraph(
        "El ancho de B (21 px) supera el grosor de cualquier trazo alfanumérico (≤ 13 px), por lo que la apertura (I ○ B) elimina los caracteres "
        "y estima el fondo local; al restarla de la imagen original, los 6 caracteres emergen con alto contraste. Luego se evalúan las componentes "
        "conectadas (<code>cv2.connectedComponentsWithStats</code>) bajo las tres reglas geométricas de <code>info_patentes.txt</code> (Unidad 7):",
        body_style
    ))
    story.append(Paragraph(
        "• <b>Regla 1 (Relación de Aspecto Individual):</b> Cada candidato verifica Alto/Ancho ∈ [1.25, 3.5] (entorno de 1.5 – 3.0), altura H ∈ [9, 30] px y Área ≥ 15 px².<br/>"
        "• <b>Regla 2 (Agrupamiento en Tripletes):</b> 3 candidatos forman un grupo válido si sus alturas difieren en ≤ 3.5 px, están alineados (|Δy| ≤ 0.35·H) y equiespaciados (0.40·H ≤ Δx ≤ 1.15·H).<br/>"
        "• <b>Regla 3 (Apareamiento de 2 Grupos de 3 Caracteres):</b> Dos tripletes colineales de igual escala separados por el espacio central de la chapa "
        "(1.25·Δx<sub>intra</sub> ≤ Δx<sub>central</sub> ≤ 2.80·Δx<sub>intra</sub>) definen la patente. La constelación de máximo puntaje (Suma de Áreas − 10·std(H)) determina la caja contenedora con margen proporcional.",
        bullet_style
    ))

    # =========================================================================
    # PÁGINA 5: PROBLEMA 2 — FIGURAS DEL PUNTO A
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("3.2.1. Etapas Intermedias de Procesamiento y Detección en las 12 Imágenes (Punto A)", h2_style))

    img_p2_det01 = load_proportional_image(os.path.join(dir_p2, "p2_etapas_detalle_img01.png"), target_width=470)
    if img_p2_det01 is not None:
        story.append(img_p2_det01)
        story.append(Paragraph(
            "Figura 5: Ilustración completa de las 8 etapas del pipeline (Puntos A y B) sobre img01.png [Patente BUF 817].",
            caption_style
        ))

    img_p2_12 = load_proportional_image(os.path.join(dir_p2, "p2_puntoA_deteccion_12_patentes.png"), target_width=460)
    if img_p2_12 is not None:
        story.append(img_p2_12)
        story.append(Paragraph(
            "Figura 6: Detección automática (caja verde) y recorte ampliado en las 12 imágenes de prueba (12/12 = 100% de efectividad).",
            caption_style
        ))

    # =========================================================================
    # PÁGINA 6: PROBLEMA 2 — PUNTO B (SEGMENTACIÓN DE CARACTERES)
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("3.3. Punto B — Algoritmo de Segmentación de Caracteres Individuales", h1_style))
    story.append(Paragraph(
        "El Punto B exige segmentar los caracteres individuales tomando como entrada exclusivamente la región de la patente detectada y recortada "
        "en el Punto A. El principal desafío técnico dentro del recorte es el marco blanco perimetral de las patentes argentinas: al binarizar con "
        "un umbral global simple (como Otsu directo), el marco superior e inferior frecuentemente queda conectado por puentes de 1 píxel con los "
        "extremos de las letras o dígitos (como ocurre en <code>img01</code>, <code>img03</code>, <code>img08</code> e <code>img11</code>), fusionando varios caracteres en una única componente conectada.",
        body_style
    ))
    story.append(Paragraph(
        "Para resolver este problema utilizando estrictamente herramientas de las Unidades 6 y 7, la función <code>segmentar_caracteres_patente</code> ejecuta cuatro etapas sobre el recorte:",
        body_style
    ))
    story.append(Paragraph(
        "1. <b>Realce Top-Hat Local (EE Rectangular 21×9):</b> Compensa gradientes de sombra sobre la chapa y atenúa la respuesta del marco continuo frente a los trazos delgados.<br/>"
        "2. <b>Binarización + Limpieza de Bordes por Reconstrucción Morfológica (<code>imclearborder</code>, Unidad 6):</b> Dado que el marco blanco toca los bordes exteriores del recorte mientras que los 6 caracteres están contenidos en el interior, la reconstrucción geodésica desde el borde (<code>imreconstruct</code>) elimina el marco blanco completo.<br/>"
        "3. <b>Selección Guiada por Consistencia Geométrica (Unidad 7):</b> Se selecciona el umbral sobre el Top-Hat local que produce exactamente 6 componentes conectadas internas con relación Alto/Ancho ∈ [1.25, 3.5], altura entre 35% y 92% del alto del recorte y dispersión máx(H) − mín(H) ≤ 4 px.<br/>"
        "4. <b>Extracción y Ordenamiento Izquierda-Derecha:</b> Las 6 regiones conexas se ordenan por coordenada x creciente (C1..C3 = Letras; C4..C6 = Dígitos), logrando segmentar correctamente los <b>72 caracteres individuales</b> de las 12 patentes (<b>72/72 = 100%</b>).",
        bullet_style
    ))

    img_p2b = load_proportional_image(os.path.join(dir_p2, "p2_puntoB_segmentacion_caracteres_12_patentes.png"), target_width=470)
    if img_p2b is not None:
        story.append(img_p2b)
        story.append(Paragraph(
            "Figura 7: Segmentación individual de los 6 caracteres (C1..C6) en las 12 patentes tras aplicar Top-Hat local + imclearborder (72/72 caracteres).",
            caption_style
        ))

    # =========================================================================
    # PÁGINA 7: REPORTE CUANTITATIVO, CASO INCLINADO Y CONCLUSIONES
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("3.4. Reporte Cuantitativo de las 12 Patentes y Caso con Inclinación", h1_style))

    data_t2 = [
        ["Imagen", "Patente", "BBox Pto. A (x, y, w×h)", "T_A", "Cand→Trip", "T_B", "Dimensiones C1..C6 (w×h px)", "Alturas [px]", "Estado"],
        ["img01.png", "BUF 817", "(333, 140, 77×33)", "140", "7 → 2", "110", "8×16, 8×15, 7×16, 8×16, 7×16, 8×15", "[16,15,16,16,16,15]", "OK (6/6)"],
        ["img02.png", "GXQ 798", "(320, 196, 73×35)", "70", "8 → 3", "70", "7×16, 7×15, 11×15, 7×15, 7×14, 8×15", "[16,15,15,15,14,15]", "OK (6/6)"],
        ["img03.png", "DMH 024", "(233, 174, 82×41)", "85", "10 → 2", "85", "10×16, 10×17, 10×16, 9×16, 9×17, 10×16", "[16,17,16,16,17,16]", "OK (6/6)"],
        ["img04.png", "LHE 986", "(312, 176, 84×42)", "105", "7 → 2", "105", "10×16, 10×18, 10×18, 10×17, 9×16, 9×16", "[16,18,18,17,16,16]", "OK (6/6)"],
        ["img05.png", "FJY 344", "(250, 108, 88×44)", "55", "10 → 2", "55", "9×19, 9×19, 8×19, 10×19, 9×18, 8×18", "[19,19,19,19,18,18]", "OK (6/6)"],
        ["img06.png", "LEH 992", "(279, 174, 108×46)", "45", "11 → 2", "45", "13×21, 13×21, 13×21, 12×20, 12×21, 12×21", "[21,21,21,20,21,21]", "OK (6/6)"],
        ["img07.png", "LOD 123", "(254, 163, 68×24)", "70", "9 → 2", "55", "7×14, 8×14, 8×13, 8×13, 7×13, 7×13", "[14,14,13,13,13,13]", "OK (6/6)"],
        ["img08.png", "JMO 337", "(185, 203, 77×32)", "110", "9 → 2", "110", "8×14, 9×15, 8×15, 8×14, 9×15, 8×14", "[14,15,15,14,15,14]", "OK (6/6)"],
        ["img09.png", "FFD 765", "(360, 232, 89×30)", "65", "9 → 2", "65", "8×16, 9×16, 9×17, 8×17, 9×18, 9×17", "[16,16,17,17,18,17]", "OK (6/6)"],
        ["img10.png", "DOA 322", "(292, 254, 79×30)", "105", "9 → 2", "105", "8×15, 8×15, 7×16, 7×15, 9×16, 7×16", "[15,15,16,15,16,16]", "OK (6/6)"],
        ["img11.png", "GMQ 569", "(255, 206, 69×28)", "125", "10 → 2", "125", "7×12, 8×12, 7×11, 7×11, 7×11, 7×11", "[12,12,11,11,11,11]", "OK (6/6)"],
        ["img12.png", "BQX 387", "(325, 191, 54×24)", "60", "12 → 2", "60", "6×12, 6×11, 5×11, 6×11, 5×11, 5×11", "[12,11,11,11,11,11]", "OK (6/6)"],
    ]
    t2 = Table(data_t2, colWidths=[42, 38, 72, 24, 42, 24, 152, 74, 42])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
        ('TEXTCOLOR', (0, 0), (-1, 0), c_primary),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 6.5),
        ('LEADING', (0, 0), (-1, -1), 8.2),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LINEABOVE', (0, 0), (-1, 0), 1.0, colors.HexColor("#334155")),
        ('LINEBELOW', (0, 0), (-1, 0), 0.6, colors.HexColor("#334155")),
        ('LINEBELOW', (0, -1), (-1, -1), 1.0, colors.HexColor("#334155")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5),
        ('TOPPADDING', (0, 0), (-1, -1), 1.5),
    ]))
    story.append(t2)
    story.append(Paragraph(
        "Tabla 2: Reporte cuantitativo de detección de patentes (Punto A) y segmentación de los 6 caracteres (Punto B) en las 12 imágenes.",
        caption_style
    ))

    img_p2_det04 = load_proportional_image(os.path.join(dir_p2, "p2_etapas_detalle_img04.png"), target_width=460)
    if img_p2_det04 is not None:
        story.append(img_p2_det04)
        story.append(Paragraph(
            "Figura 8: Etapas de detección y segmentación sobre img04.png [LHE 986], evidenciando robustez ante perspectiva oblicua y poste de oclusión cercano.",
            caption_style
        ))

    # =========================================================================
    # PÁGINA 8: CONCLUSIONES Y DISCUSIÓN FINAL
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("4. Conclusiones y Discusión Final", h1_style))
    story.append(Paragraph(
        "A partir de los desarrollos teóricos y experimentales llevados a cabo en el marco de este trabajo práctico, se concluye:",
        body_style
    ))
    story.append(Paragraph(
        "1. <b>Invarianza frente a iluminación no uniforme (Unidades 3 y 6):</b> Tanto en <code>monedas.jpg</code> como en las 12 escenas vehiculares, "
        "la umbralización global directa sobre niveles de gris fracasa debido a los gradientes de iluminación y reflejos solares. En el Problema 1, "
        "la magnitud del Gradiente de Sobel anuló la rampa suave del fondo; en el Problema 2, la Transformada Top-Hat con EE rectangular 21×9 actuó como "
        "un filtro pasa-altos morfológico sintonizado a la escala de los trazos alfanuméricos.<br/>"
        "2. <b>Eficacia de la Reconstrucción Morfológica Binaria (Unidad 6):</b> Los algoritmos geodésicos <code>imfillhole</code> e <code>imclearborder</code> "
        "resultaron determinantes en ambos problemas: <code>imfillhole</code> convirtió los contornos cerrados del gradiente en máscaras sólidas sin alterar "
        "su perímetro externo, mientras que <code>imclearborder</code> eliminó el fondo exterior en los dados (Punto 1.C) y el marco blanco perimetral de las patentes (Punto 2.B).<br/>"
        "3. <b>Poder discriminante del Factor de Forma y relaciones estructurales (Unidad 7):</b> El descriptor adimensional ρ = 4πA/P² con un único umbral teórico "
        "(ρ = 0.80) separó círculos (monedas) de cuadrados (dados) en el plano general y puntos circulares superiores de puntos elípticos laterales dentro de cada dado. "
        "Asimismo, la combinación de relación de aspecto y apareamiento de dos tripletes colineales alcanzó 100% de exactitud en las 12 patentes y sus 72 caracteres individuales.",
        bullet_style
    ))

    story.append(Spacer(1, 5))
    story.append(Paragraph("Síntesis Comparativa de Decisiones de Diseño y Paradigmas de Solución:", h2_style))
    data_t_cierre = [
        [Paragraph("<b>Eje Técnico</b>", ParagraphStyle('C1', parent=body_style, fontName='Helvetica-Bold')),
         Paragraph("<b>Enfoque Clásico Descartado</b>", ParagraphStyle('C2', parent=body_style, fontName='Helvetica-Bold')),
         Paragraph("<b>Solución Implementada y Ventaja Clave</b>", ParagraphStyle('C3', parent=body_style, fontName='Helvetica-Bold'))],
        [Paragraph("<b>Segmentación P1</b>", body_style), Paragraph("Umbral global de Otsu directo (T = 115)", body_style), Paragraph("Gradiente de Sobel + umbral estadístico + imfillhole: invariante a gradiente lumínico.", body_style)],
        [Paragraph("<b>Moneda vs. Dado</b>", body_style), Paragraph("Clasificación solo por área o caja contenedora", body_style), Paragraph("Factor de Forma ρ = 4πA/P² (umbral 0.80): invarianza a escala y rotación.", body_style)],
        [Paragraph("<b>Caras del Dado</b>", body_style), Paragraph("Conteo directo de todos los puntos oscuros", body_style), Paragraph("imclearborder + filtro ρ &gt; 0.80: descarta puntos elípticos de caras laterales.", body_style)],
        [Paragraph("<b>Detección Patente</b>", body_style), Paragraph("Plantillas fijas o detectores de bordes genéricos", body_style), Paragraph("Top-Hat (21×9) + apareamiento de dos tripletes colineales: 12/12 (100%).", body_style)],
        [Paragraph("<b>Marco Perimetral</b>", body_style), Paragraph("Erosión destructiva o recorte porcentual fijo", body_style), Paragraph("imclearborder geodésico sobre Top-Hat local: preserva trazos y logra 72/72 (100%).", body_style)]
    ]
    t_cierre = Table(data_t_cierre, colWidths=[95, 175, 240])
    t_cierre.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(t_cierre)
    story.append(Paragraph(
        "Tabla 3: Justificación técnica comparativa de las decisiones de diseño adoptadas en la resolución del TP2.",
        caption_style
    ))

    # Compilar documento
    doc.build(story, canvasmaker=AcademicNumberedCanvas)
    print(f"[OK] Informe académico compilado exitosamente en: {output_pdf}")


if __name__ == "__main__":
    compilar_informe_completo(pdf_out_tp2)
