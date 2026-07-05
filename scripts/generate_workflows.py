#!/usr/bin/env python3
"""
Genera los 9 workflows de GitHub Actions, uno por paquete.

Cada workflow tiene su propio archivo, environment único, y confirmación
específica, para máxima seguridad y aislamiento.
"""

from pathlib import Path

# Cada paquete tiene un slug ÚNICO para diferenciarlo (incluso los que
# solo difieren en guión/underscore).
PACKAGES = [
    # (nombre_pypi, slug_único_para_workflow_y_env)
    ("blindata-pro",           "blindata-pro"),
    ("blindata-cl",            "blindata-cl"),
    ("blindata_pro",           "blindata-pro-underscore"),   # slug diferenciado
    ("blindatapro",            "blindatapro"),
    ("blindata-community",     "blindata-community"),
    ("blindata-starter",       "blindata-starter"),
    ("blindata-professional",  "blindata-professional"),
    ("blindata-business",      "blindata-business"),
    ("blindata-enterprise",    "blindata-enterprise"),
]

ROOT = Path(__file__).parent.parent
WORKFLOWS_DIR = ROOT / ".github" / "workflows"

WORKFLOW_TEMPLATE = """name: Publish {pypi_name}

# Este workflow publica el placeholder {pypi_name} a PyPI usando
# Trusted Publishing (OIDC). NO usa tokens de PyPI.
# Se dispara manualmente desde la interfaz de GitHub Actions.

on:
  workflow_dispatch:
    inputs:
      confirm:
        description: 'Escribe "PUBLISH-{slug}" para confirmar'
        required: true
        type: string

permissions:
  id-token: write   # obligatorio para Trusted Publishing
  contents: read

jobs:
  guard:
    name: Confirmar intención
    runs-on: ubuntu-latest
    steps:
      - name: Verificar confirmación exacta
        run: |
          EXPECTED="PUBLISH-{slug}"
          if [ "${{{{ inputs.confirm }}}}" != "$EXPECTED" ]; then
            echo "❌ Confirmación inválida."
            echo "   Recibido: ${{{{ inputs.confirm }}}}"
            echo "   Esperado: $EXPECTED"
            exit 1
          fi
          echo "✅ Confirmación válida para {pypi_name}"

  build-and-publish:
    name: Build y publish {pypi_name}
    needs: guard
    runs-on: ubuntu-latest

    environment:
      name: pypi-{slug}
      url: https://pypi.org/project/{pypi_name}/

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Setup Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Instalar herramientas de build
        run: python -m pip install --upgrade build

      - name: Regenerar paquete desde template
        run: python scripts/generate_packages.py

      - name: Build del paquete {pypi_name}
        run: |
          cd "packages/{pypi_name}"
          python -m build

      - name: Verificar artefactos construidos
        run: |
          echo "Contenido de packages/{pypi_name}/dist/:"
          ls -la "packages/{pypi_name}/dist/"

      - name: Publish a PyPI vía Trusted Publishing
        uses: pypa/gh-action-pypi-publish@release/v1
        with:
          packages-dir: packages/{pypi_name}/dist/
          verify-metadata: true
          skip-existing: false
"""


def generate_workflow(pypi_name: str, slug: str) -> None:
    content = WORKFLOW_TEMPLATE.format(
        pypi_name=pypi_name,
        slug=slug,
    )
    filename = f"publish-{slug}.yml"
    workflow_path = WORKFLOWS_DIR / filename
    workflow_path.write_text(content, encoding="utf-8")
    print(f"✓ Workflow: {filename} → env: pypi-{slug}")


def main() -> None:
    WORKFLOWS_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Generando {len(PACKAGES)} workflows únicos...\n")
    seen_slugs = set()
    for pypi_name, slug in PACKAGES:
        if slug in seen_slugs:
            raise ValueError(f"❌ Slug duplicado detectado: {slug}. Cada paquete debe tener slug único.")
        seen_slugs.add(slug)
        generate_workflow(pypi_name, slug)
    print(f"\n✅ Los {len(PACKAGES)} workflows están listos con slugs únicos verificados")


if __name__ == "__main__":
    main()
