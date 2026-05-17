"""
Genera el documento Word de entrega (componente práctico Fase 4).
Ejecutar: python generar_documento_word.py
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt


def agregar_titulo(doc: Document, texto: str, nivel: int = 1) -> None:
    doc.add_heading(texto, level=nivel)


def agregar_parrafo(doc: Document, texto: str, negrita: bool = False) -> None:
    p = doc.add_paragraph()
    run = p.add_run(texto)
    run.bold = negrita
    run.font.size = Pt(12)


def generar() -> Path:
    doc = Document()
    estilo_normal = doc.styles["Normal"]
    estilo_normal.font.name = "Times New Roman"
    estilo_normal.font.size = Pt(12)

    # --- Portada ---
    for _ in range(6):
        doc.add_paragraph()

    titulo = doc.add_paragraph()
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = titulo.add_run(
        "Sistema Integral de Gestión de Clientes, Servicios y Reservas\n"
        "Software FJ"
    )
    run.bold = True
    run.font.size = Pt(16)

    subtitulo = doc.add_paragraph()
    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run2 = subtitulo.add_run(
        "\nComponente Práctico - Actividad 4\n"
        "Curso: Programación 213023\n"
        "Universidad Nacional Abierta y a Distancia (UNAD)\n"
        "Vicerrectoría Académica y de Investigación"
    )
    run2.font.size = Pt(12)

    doc.add_paragraph()
    grupo = doc.add_paragraph()
    grupo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    grupo.add_run(
        "Grupo: [Indicar código del grupo]\n"
        "Integrantes:\n"
        "1. [Nombre completo del estudiante 1]\n"
        "2. [Nombre completo del estudiante 2]\n"
        "3. [Nombre completo del estudiante 3]\n"
        "4. [Nombre completo del estudiante 4]\n"
        "5. [Nombre completo del estudiante 5]\n"
    )

    fecha_p = doc.add_paragraph()
    fecha_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fecha_p.add_run(f"\nFecha: {date.today().strftime('%d de %B de %Y')}")

    doc.add_page_break()

    # --- Introducción ---
    agregar_titulo(doc, "Introducción", 1)
    agregar_parrafo(
        doc,
        "La empresa Software FJ ofrece servicios de reserva de salas, alquiler de equipos "
        "tecnológicos y asesorías especializadas. Para garantizar la estabilidad y robustez "
        "de sus operaciones digitales, se desarrolló un sistema integral orientado a objetos "
        "en Python que gestiona clientes, servicios y reservas sin utilizar bases de datos, "
        "almacenando la información en estructuras en memoria y registrando eventos y errores "
        "en un archivo de logs.",
    )
    agregar_parrafo(
        doc,
        "El presente trabajo corresponde al Ejercicio 1 de la Fase 4 del curso Programación "
        "213023. Su propósito es evidenciar la aplicación de abstracción, herencia, "
        "polimorfismo, encapsulación y manejo avanzado de excepciones, de modo que la "
        "aplicación continúe ejecutándose aun cuando se presenten datos inválidos, "
        "operaciones no permitidas o servicios no disponibles.",
    )
    agregar_parrafo(
        doc,
        "La solución implementa una clase abstracta Entidad, la clase Cliente con validaciones "
        "estrictas, la jerarquía abstracta Servicio con tres especializaciones "
        "(ReservaSala, AlquilerEquipo y AsesoriaEspecializada), y la clase Reserva con "
        "estados pendiente, confirmada, cancelada y procesada. Además, incorpora excepciones "
        "personalizadas, bloques try/except, try/except/else, try/except/finally y "
        "encadenamiento de excepciones mediante raise ... from ....",
    )

    # --- Enlace GitHub ---
    agregar_titulo(doc, "Enlace del repositorio en GitHub", 1)
    agregar_parrafo(
        doc,
        "Repositorio del proyecto (actualizar con el enlace real del grupo):",
        negrita=True,
    )
    enlace = doc.add_paragraph()
    enlace.add_run("https://github.com/jennymorales0812-lang/software-fj-fase4")
    agregar_parrafo(
        doc,
        "Estructura principal del repositorio:",
    )
    estructura = [
        "FASE4_PROGRAMACION/main.py - Punto de entrada y simulación de operaciones",
        "FASE4_PROGRAMACION/cliente.py - Clase Cliente",
        "FASE4_PROGRAMACION/servicios.py - Servicios especializados",
        "FASE4_PROGRAMACION/reserva.py - Clase Reserva",
        "FASE4_PROGRAMACION/gestor.py - Gestor central del sistema",
        "FASE4_PROGRAMACION/excepciones.py - Excepciones personalizadas",
        "FASE4_PROGRAMACION/registro_logs.py - Registro en archivo",
        "FASE4_PROGRAMACION/logs/software_fj.log - Archivo de eventos y errores",
    ]
    for item in estructura:
        doc.add_paragraph(item, style="List Bullet")

    agregar_titulo(doc, "Descripción técnica del sistema", 2)
    agregar_parrafo(
        doc,
        "El programa simula al menos doce operaciones, incluyendo registros válidos e "
        "inválidos de clientes, creación correcta e incorrecta de servicios, y reservas "
        "exitosas y fallidas. Cada error es capturado de forma controlada y registrado en "
        "el archivo de logs, permitiendo que la ejecución continúe sin interrupciones.",
    )

    # --- Conclusiones ---
    agregar_titulo(doc, "Conclusiones", 1)
    agregar_parrafo(
        doc,
        "El desarrollo del sistema integral para Software FJ permitió consolidar "
        "competencias en programación orientada a objetos y en el manejo profesional de "
        "excepciones. La separación en módulos facilitó la mantenibilidad y la extensión "
        "futura del software, mientras que las clases abstractas y el polimorfismo "
        "posibilitaron representar distintos tipos de servicios con un mismo contrato.",
    )
    agregar_parrafo(
        doc,
        "El uso de excepciones personalizadas y de encadenamiento mejoró la trazabilidad "
        "de los errores, y el archivo de logs aportó evidencia auditable de cada evento. "
        "La simulación demostró que, ante entradas incorrectas o reglas de negocio "
        "incumplidas, la aplicación permanece estable y comunica mensajes claros al usuario.",
    )
    agregar_parrafo(
        doc,
        "Como trabajo colaborativo, la integración mediante GitHub favoreció la "
        "participación de todos los integrantes del equipo. Se recomienda, para "
        "evoluciones posteriores, incorporar persistencia en archivos JSON o una interfaz "
        "gráfica, manteniendo el mismo diseño orientado a objetos y el registro centralizado "
        "de excepciones.",
    )

    # --- Referencias APA ---
    agregar_titulo(doc, "Referencias", 1)
    referencias = [
        "Cuevas Álvarez, A. (2016). Python 3: Curso práctico. RAMA Editorial. "
        "https://elibronet.bibliotecavirtual.unad.edu.co/es/ereader/unad/106404?page=373",
        "Fabrizio Romano, B. Baka, & D. Phillips. (2019). Getting started with Python: "
        "Understand key data structures and use Python in object-oriented programming. "
        "Packt Publishing. https://research-ebscocom.bibliotecavirtual.unad.edu.co/",
        "Python Software Foundation. (2024). El tutorial de Python: Errores y excepciones. "
        "https://docs.python.org/es/3.12/tutorial/errors.html",
        "Silva, F. D. (2025). Basics of using GitHub [Objeto_virtual_de_Informacion_OVI]. "
        "Universidad Nacional Abierta y a Distancia. "
        "https://repository.unad.edu.co/handle/10596/75882",
        "Universidad Nacional Abierta y a Distancia. (2026). Guía de aprendizaje para el "
        "desarrollo del componente práctico del curso Programación 213023.",
        "Van Rossum, G., & Drake Jr, F. L. (2024). El tutorial de Python. "
        "Python Software Foundation. https://docs.python.org/es/3.12/tutorial/",
        "Zambrano, J. P. (2025). Introducción al uso de GitHub "
        "[Objeto_virtual_de_Informacion_OVI]. Universidad Nacional Abierta y a Distancia. "
        "https://repository.unad.edu.co/handle/10596/75876",
    ]
    for ref in referencias:
        p = doc.add_paragraph(ref)
        p.paragraph_format.left_indent = Pt(36)
        p.paragraph_format.first_line_indent = Pt(-36)

    ruta_salida = Path(__file__).resolve().parent / "Informe_Fase4_Software_FJ.docx"
    doc.save(ruta_salida)
    return ruta_salida


if __name__ == "__main__":
    archivo = generar()
    print(f"Documento generado: {archivo}")
