#!/usr/bin/env python3
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle,
    KeepTogether,
)


ROOT = Path(__file__).resolve().parent


def build_pdf(output):
    output = Path(output)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="CoverTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=29,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#172554"),
    ))
    styles.add(ParagraphStyle(
        name="CoverSubtitle",
        parent=styles["Normal"],
        fontSize=12,
        leading=18,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#334155"),
    ))
    styles.add(ParagraphStyle(
        name="SectionTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=20,
        textColor=colors.HexColor("#1E3A8A"),
        spaceBefore=10,
        spaceAfter=8,
    ))
    styles.add(ParagraphStyle(
        name="SubSection",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#0369A1"),
        spaceBefore=7,
        spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="BodySmall",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#1E293B"),
    ))
    styles.add(ParagraphStyle(
        name="BulletSmall",
        parent=styles["BodyText"],
        fontSize=9,
        leading=12,
        leftIndent=14,
        firstLineIndent=-7,
        textColor=colors.HexColor("#1E293B"),
    ))

    doc = SimpleDocTemplate(
        str(output),
        pagesize=A4,
        leftMargin=1.7 * cm,
        rightMargin=1.7 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
        title="Laboratorio 3 - ISA, Ensamblador y Simulador",
        author="Grupo 27",
    )

    def header_footer(canvas, page_doc):
        canvas.saveState()
        width, height = A4
        canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
        canvas.line(1.7 * cm, 1.15 * cm, width - 1.7 * cm, 1.15 * cm)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#64748B"))
        canvas.drawString(1.7 * cm, 0.75 * cm, "Laboratorio 3 - Arquitectura de Computadores")
        canvas.drawRightString(width - 1.7 * cm, 0.75 * cm, str(canvas.getPageNumber()))
        canvas.restoreState()

    story = []

    if (ROOT / "logo_unam.png").exists():
        from reportlab.lib.utils import ImageReader
        logo_path = str(ROOT / "logo_unam.png")
        try:
            story.append(Spacer(1, 0.8 * cm))
            from reportlab.platypus import Image
            story.append(Image(logo_path, width=3.2 * cm, height=3.2 * cm))
        except Exception:
            pass

    story.append(Spacer(1, 0.7 * cm))
    story.append(Paragraph("LABORATORIO 3", styles["CoverSubtitle"]))
    story.append(Spacer(1, 0.25 * cm))
    story.append(Paragraph(
        "Diseño de ISA de 16 bits,<br/>ensamblador y simulador funcional",
        styles["CoverTitle"],
    ))
    story.append(Spacer(1, 0.6 * cm))
    story.append(Paragraph(
        "Arquitectura de Computadores - FI-UNaM",
        styles["CoverSubtitle"],
    ))
    story.append(Spacer(1, 1.2 * cm))

    summary = [
        ("55", "pruebas aprobadas"),
        ("31/31", "interfaces reales PASS"),
        ("37", "módulos legacy asociados"),
        ("88,35%", "reducción integrada"),
    ]
    data = [[Paragraph(v, ParagraphStyle(
        name="MetricValue",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=14,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1D4ED8"),
    )) for v, _ in summary],
            [Paragraph(t, ParagraphStyle(
                name="MetricLabel",
                parent=styles["Normal"],
                fontSize=8,
                alignment=TA_CENTER,
                textColor=colors.HexColor("#475569"),
            )) for _, t in summary]]
    table = Table(data, colWidths=[4.2 * cm] * 4)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EFF6FF")),
        ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#BFDBFE")),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#DBEAFE")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story.append(table)
    story.append(Spacer(1, 1.5 * cm))
    story.append(Paragraph(
        "<b>Estado:</b> proyecto cerrado para entrega",
        ParagraphStyle(
            name="Status",
            parent=styles["Normal"],
            alignment=TA_CENTER,
            fontSize=11,
            textColor=colors.HexColor("#166534"),
        ),
    ))
    story.append(PageBreak())

    def section(title):
        story.append(Paragraph(title, styles["SectionTitle"]))

    def subsection(title):
        story.append(Paragraph(title, styles["SubSection"]))

    def bullets(items):
        for item in items:
            story.append(Paragraph("• " + item, styles["BulletSmall"]))

    def paragraph(text):
        story.append(Paragraph(text, styles["BodySmall"]))

    section("1. Resumen ejecutivo")
    paragraph(
        "El proyecto implementa una arquitectura LC-3 extendida de 16 bits, con "
        "opcode fijo de 5 bits, memoria direccionable por byte, ensamblador independiente, "
        "simulador funcional e interfaz gráfica. El diseño incluye operaciones primitivas "
        "para aritmética de punto fijo y evita instrucciones hardware para funciones "
        "trascendentes o punto flotante."
    )
    bullets([
        "ISA definida formalmente en ISA_SPEC.md.",
        "Memoria de 65.536 bytes, little-endian.",
        "Banco de 8 registros generales de 16 bits.",
        "Ensamblador de dos pasadas y enlace básico.",
        "Simulador con métricas dinámicas y espaciales.",
        "31 interfaces ejecutables y verificadas.",
        "Interfaz gráfica con editor, consola, registros y memoria.",
    ])

    section("2. Arquitectura implementada")
    subsection("Modelo de registros y memoria")
    bullets([
        "R0-R7: registros generales de 16 bits.",
        "R6: puntero de pila recomendado.",
        "R7: dirección de retorno para JSR.",
        "Banderas N, Z, P, C y V.",
        "Instrucciones clásicas de 2 bytes.",
        "Extensiones EXT de 4 bytes.",
        "Alineación par obligatoria para instrucciones y palabras.",
    ])
    subsection("Control de flujo")
    bullets([
        "BR basado en condiciones N, Z y P.",
        "JSR y JSRR guardan PC+2 en R7.",
        "JMP realiza salto indirecto sin retorno.",
        "RET usa R7.",
        "TRAP proporciona servicios y HALT.",
        "Los destinos impares producen errores de alineación.",
    ])
    subsection("Restricciones respetadas")
    bullets([
        "No existen opcodes SQRT, POW, EXP, LOG, SIN, COS, TAN, ASIN, ACOS, ATAN, SINH, COSH, TANH ni factorial.",
        "Las rutinas matemáticas usan operaciones primitivas y estructuras de punto fijo.",
        "No se permite emulación IEEE 754.",
    ])

    section("3. Ensamblador")
    paragraph(
        "El ensamblador analiza en dos pasadas los módulos fuente, calcula símbolos y "
        "direcciones, codifica las instrucciones y genera imágenes HEX, BIN o DEC."
    )
    subsection("Directivas admitidas")
    bullets([
        ".ORIG establece el origen.",
        ".END termina el módulo.",
        ".FILL reserva una palabra.",
        ".BLKW reserva palabras.",
        ".STRINGZ escribe texto terminado en cero.",
        ".BYTE escribe un byte.",
        ".ALIGN2 fuerza alineación.",
        ".EXTERNAL declara símbolos importados.",
        ".GLOBAL declara símbolos exportados.",
    ])
    paragraph(
        "Si una sección de datos deja el contador de ubicación en dirección impar, "
        "el ensamblador inserta automáticamente un byte nulo antes de la siguiente instrucción."
    )

    section("4. Simulador")
    paragraph(
        "El simulador mantiene 65.536 bytes de memoria y ejecuta el ciclo fetch-decode-execute "
        "sin leer archivos fuente. Carga únicamente imágenes generadas por el ensamblador."
    )
    bullets([
        "Carga HEX, BIN y DEC.",
        "Valida alineación de palabra y control de flujo.",
        "Ejecuta operaciones aritméticas, lógicas y EXT.",
        "Soporta salida automática y entrada batch.",
        "Reporta HALT, PC, registros, banderas y métricas.",
        "Detecta división por cero y direcciones fuera de rango.",
    ])

    section("5. Interfaz gráfica")
    paragraph(
        "La GUI proporciona la operación completa del proyecto desde una única aplicación "
        "visual con barra superior, editor, consola y paneles de resultados."
    )
    subsection("Uso paso a paso")
    gui_steps = [
        "Abrir un archivo con el botón Abrir o Ctrl+O.",
        "Editar el código fuente en el panel CÓDIGO FUENTE.",
        "Guardar con el botón Guardar.",
        "Seleccionar HEX o BIN como formato de salida.",
        "Escribir una entrada opcional en el campo ENTRADA.",
        "Ensamblar con el botón Ensamblar.",
        "Ejecutar con el botón Ejecutar o F5.",
        "Consultar la salida y errores en CONSOLA.",
        "Revisar R0-R7 y métricas en REGISTROS.",
        "Consultar memoria hexadecimal y ASCII desde MEMORIA.",
    ]
    for index, text in enumerate(gui_steps, 1):
        story.append(Paragraph("%d. %s" % (index, text), styles["BulletSmall"]))

    subsection("Pestañas de trabajo")
    bullets([
        "CONSOLA: salida del sistema, errores y métricas.",
        "REGISTROS: R0-R7, PC, flags, origen y uso de memoria.",
        "MEMORIA: inspección por dirección hexadecimal.",
        "BENCHMARKS: Reales 31, Migrados 7, Integrado y Cierre.",
        "REPORTES: carga de Markdown, regeneración y comparación de optimización.",
    ])

    section("6. Benchmarks")
    subsection("Benchmark real de las 31 interfaces")
    bench_data = [
        ["Métrica", "Resultado"],
        ["Interfaces aprobadas", "31/31"],
        ["Instrucciones globales", "292"],
        ["Mínimo por interfaz", "5"],
        ["Máximo por interfaz", "28"],
        ["Promedio por interfaz", "9.42"],
        ["Error absoluto máximo", "0"],
        ["HALT", "Sí, en todas las interfaces"],
    ]
    table = Table(bench_data, colWidths=[7.2 * cm, 7.2 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1D4ED8")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(table)

    subsection("Benchmark integrado")
    integrated_data = [
        ["Métrica", "Optimizado", "Referencia"],
        ["Instrucciones totales", "44.225", "379.579"],
        ["Instrucciones de usuario", "20.084", "357.505"],
        ["Instrucciones de SO", "24.141", "22.074"],
        ["Reducción total", "88,35%", "-"],
    ]
    table = Table(integrated_data, colWidths=[7.2 * cm, 3.6 * cm, 3.6 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0369A1")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(table)

    subsection("Migración de los 37 módulos legacy")
    paragraph(
        "El proyecto conserva los 37 archivos originales en lib/. Se agregó una matriz "
        "reproducible que genera y verifica una fuente ISA ejecutable para cada módulo "
        "legacy y documenta su rutinas equivalente en MIGRATION_STATUS.md."
    )
    bullets([
        "Inventario: 37/37 módulos.",
        "Fuentes migradas generadas: 37/37.",
        "Ejecutables verificadas con HALT: 37/37.",
        "Cobertura por interfaz: 31/31.",
        "Se conserva una distinción explícita entre equivalencia funcional y traducción textual completa.",
    ])

    section("7. Optimización")
    bullets([
        "MUL/MULH reemplazan multiplicaciones manuales.",
        "DIV/REM reemplazan división larga en casos exactos.",
        "SHL/SHR/ASR sustituyen corrimientos bit a bit.",
        "CMP permite terminar bucles sin secuencias ADD/BR.",
        "ZEXT8/SEXT8 simplifican conversiones de bytes.",
        "LDABS/STABS reducen cargas de base.",
        "ADDC optimiza SUMOVER.",
        "LEA16 simplifica punteros.",
        "Las rutinas trigonométricas usan tablas y operaciones primitivas.",
    ])

    section("8. Pruebas y reproducibilidad")
    paragraph("Verificación completa:")
    test_data = [
        ["Comando", "Resultado"],
        ["python -m unittest -v test_assembler.py test_simulator.py test_integrated.py", "55 pruebas OK"],
        ["python real_benchmark.py", "31/31 PASS"],
        ["python scientific_closure.py", "Error máximo 0"],
        ["python integrated_benchmark.py --max-instructions 2000000", "44.225 instrucciones"],
        ["python migrate_legacy_modules.py", "37/37 ejecutables"],
        ["python gui.py --smoke-benchmarks", "31 reales y 7 migrados"],
    ]
    table = Table(test_data, colWidths=[10.7 * cm, 3.7 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#172554")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Courier"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.8),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
        ("ROWBACKGUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(table)

    section("9. Ejecución rápida")
    command_table = [
        ["Tarea", "Comando"],
        ["Ensamblar", "python assembler.py benchmark/migrated_easy.asm -o benchmark/migrated_easy.hex --format hex"],
        ["Ejecutar", "python simulator.py benchmark/migrated_easy.hex --format hex --batch --max-instructions 10000"],
        ["Abrir GUI", "python gui.py"],
        ["Pruebas", "python -m unittest -v test_assembler.py test_simulator.py test_integrated.py"],
        ["Benchmark real", "python real_benchmark.py"],
        ["Cierre científico", "python scientific_closure.py"],
        ["Benchmark integrado", "python integrated_benchmark.py --max-instructions 2000000"],
    ]
    table = Table(command_table, colWidths=[4.0 * cm, 10.4 * cm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0369A1")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Courier"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(table)

    section("10. Conclusión")
    paragraph(
        "El proyecto entrega un núcleo completo de ISA, ensamblador, enlazador básico, "
        "simulador funcional e interfaz gráfica. Las verificaciones principales producen "
        "resultados reproducibles y error máximo cero en las interfaces públicas."
    )
    paragraph(
        "Las optimizaciones reducen sustancialmente las instrucciones dinámicas sin incorporar "
        "operaciones trascendentes por hardware ni utilizar punto flotante. La entrega incluye "
        "documentación técnica, reportes automáticos, pruebas unitarias y una guía de ejecución."
    )

    story.append(Spacer(1, 0.8 * cm))
    story.append(Paragraph(
        "ESTADO FINAL: PROYECTO CERRADO PARA ENTREGA",
        ParagraphStyle(
            name="FinalStatus",
            parent=styles["Heading2"],
            alignment=TA_CENTER,
            fontName="Helvetica-Bold",
            fontSize=13,
            textColor=colors.HexColor("#166534"),
        ),
    ))

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)


def main():
    pdf = ROOT / "informe_proyecto.pdf"
    markdown = ROOT / "informe_markdown.md"
    build_pdf(pdf)
    print("Informe PDF:", pdf)
    print("Fuente Markdown:", markdown)


if __name__ == "__main__":
    main()
