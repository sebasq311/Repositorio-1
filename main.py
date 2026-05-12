# ══════════════════════════════════════════════════════════════
# proyecto.py · Ficha 3236582 · SENA CTM Itagüí
# ══════════════════════════════════════════════════════════════

nombre_proyecto = "ParkGrid"

descripcion = "Aplicación desarrollada para crear, administrar y eliminar parqueaderos dentro del sistema de manera rápida y organizada."

tecnologias = ["Python", "MySQL", "HTML", "CSS",'yo']

integrantes = [
    "Sebastian Restrepo Quijano"
    "Jorge Alexander Molina"
    "Juan Tirado"
]

funcionalidades = [
    "Creación de parqueaderos",
    "Eliminación de parqueaderos",
    "Administración de espacios",
    "Registro de información",
    "Visualización de parqueaderos"
]


def mostrar_info():
    print(f"Proyecto:      {nombre_proyecto}")
    print(f"Descripción:   {descripcion}")
    print(f"Equipo:        {', '.join(integrantes)}")
    print(f"Tecnologías:   {', '.join(tecnologias)}")
    print(f"Funcionalidades:")
    for f in funcionalidades:
        print(f"  - {f}")


mostrar_info()