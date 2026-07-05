#!/usr/bin/env python3
"""
Genera los 9 paquetes placeholder a partir de templates.

Ejecutar desde la raíz del repo blindata-defense:
    python scripts/generate_packages.py

Esto crea packages/<nombre>/ con pyproject.toml, __init__.py, LICENSE, README.
"""

import shutil
from pathlib import Path

# Paquetes a generar. El nombre en PyPI usa guiones o guiones bajos según
# el registrado. El nombre del módulo Python siempre usa guiones bajos.
PACKAGES = [
    # (nombre_pypi, nombre_modulo_python)
    ("blindata-pro",           "blindata_pro"),
    ("blindata-cl",            "blindata_cl"),
    ("blindata_pro",           "blindata_pro_alt"),   # variante con underscore como nombre PyPI
    ("blindatapro",            "blindatapro"),
    ("blindata-community",     "blindata_community"),
    ("blindata-starter",       "blindata_starter"),
    ("blindata-professional",  "blindata_professional"),
    ("blindata-business",      "blindata_business"),
    ("blindata-enterprise",    "blindata_enterprise"),
]

ROOT = Path(__file__).parent.parent
PACKAGES_DIR = ROOT / "packages"

PYPROJECT_TEMPLATE = """[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "{pypi_name}"
version = "0.0.0"
description = "Reserved name — Noesis SpA. See https://blindata.cl"
readme = "README.md"
license = {{text = "Proprietary"}}
requires-python = ">=3.10"
authors = [
    {{name = "Noesis SpA", email = "security@blindata.cl"}},
]
keywords = ["reserved", "namespace", "defense", "noesis"]
classifiers = [
    "Development Status :: 7 - Inactive",
    "Intended Audience :: Developers",
    "License :: Other/Proprietary License",
    "Operating System :: OS Independent",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
]

[project.urls]
Homepage = "https://blindata.cl"
"Real package (Community)" = "https://pypi.org/project/blindata/"
"Source" = "https://github.com/inostroza-Daniela/blindata-defense"
"Security" = "https://github.com/inostroza-Daniela/blindata-defense/blob/main/SECURITY.md"

[tool.setuptools.packages.find]
include = ["{module_name}*"]
"""


def render_pyproject(pypi_name: str, module_name: str) -> str:
    return PYPROJECT_TEMPLATE.format(pypi_name=pypi_name, module_name=module_name)


def generate_package(pypi_name: str, module_name: str) -> None:
    pkg_dir = PACKAGES_DIR / pypi_name
    module_dir = pkg_dir / module_name

    # Limpieza previa por si se regenera
    if pkg_dir.exists():
        shutil.rmtree(pkg_dir)

    pkg_dir.mkdir(parents=True)
    module_dir.mkdir()

    # 1. pyproject.toml — metadata mínima y defensiva
    (pkg_dir / "pyproject.toml").write_text(
        render_pyproject(pypi_name, module_name), encoding="utf-8"
    )

    # 2. Módulo Python — placeholder con NotImplementedError inmediato
    shutil.copy(PACKAGES_DIR / "_placeholder_init.py", module_dir / "__init__.py")

    # 3. LICENSE propietaria explícita
    shutil.copy(PACKAGES_DIR / "_placeholder_LICENSE.txt", pkg_dir / "LICENSE")

    # 4. README público con justificación defensiva transparente
    shutil.copy(PACKAGES_DIR / "_placeholder_README.md", pkg_dir / "README.md")

    print(f"✓ Generado: {pypi_name} → {pkg_dir}")


def main() -> None:
    print(f"Generando {len(PACKAGES)} paquetes placeholder...\n")
    for pypi_name, module_name in PACKAGES:
        generate_package(pypi_name, module_name)
    print(f"\n✅ Los {len(PACKAGES)} paquetes están listos en {PACKAGES_DIR}")


if __name__ == "__main__":
    main()
