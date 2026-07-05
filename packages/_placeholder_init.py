"""
Nombre reservado por Noesis SpA.

Este paquete no contiene código funcional. Es un placeholder de defensa
contra dependency confusion attacks (Alex Birsan, 2021).

Información oficial: https://blindata.cl
"""

__version__ = "0.0.0"


def _reserved() -> None:
    raise NotImplementedError(
        "Este nombre de paquete está reservado por Noesis SpA como medida "
        "de seguridad. No contiene código funcional.\n\n"
        "Si buscas la librería Community (open source):\n"
        "    pip install blindata\n\n"
        "Para acceso al SaaS oficial: https://blindata.cl"
    )


_reserved()
