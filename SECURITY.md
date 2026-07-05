# Política de Seguridad — blindata-defense

Este repositorio contiene los placeholders defensivos de Noesis SpA para el ecosistema Blindata en PyPI.

## Modelo de amenazas cubierto

Este repositorio mitiga los siguientes vectores conocidos:

- **Dependency confusion attack** ([Birsan, 2021](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610))
- **Typosquatting** con variantes plausibles del nombre `blindata`
- **Namespace pollution** en el ecosistema PyPI relacionado con la marca

## Publicación segura vía Trusted Publishing

- La publicación usa **Trusted Publishing con OIDC** entre GitHub Actions y PyPI. No hay tokens de PyPI almacenados en secretos de GitHub, en el repositorio, ni en ninguna máquina de desarrollo.
- El workflow requiere confirmación manual explícita (escribir la palabra `PUBLISH`).
- El job de publicación está protegido por un GitHub Environment (`pypi`) que puede requerir aprobación manual adicional.
- Los permisos del workflow son mínimos: `id-token: write` (solo para OIDC) y `contents: read`.

## Rotación de credenciales

Como no se usan tokens de PyPI, no hay credenciales que rotar. La confianza entre GitHub y PyPI se basa en:

- El identificador del repositorio (`inostroza-Daniela/blindata-defense`)
- El nombre del workflow (`publish.yml`)
- El environment de GitHub (`pypi`)

Si alguno de estos cambia, la confianza se rompe automáticamente y hay que reconfigurarla en PyPI.

## Reporte de vulnerabilidades

Si detectas alguna de las siguientes situaciones, repórtala inmediatamente:

- Uno de los placeholders publica una versión que **no** proviene de este workflow oficial
- Una nueva variante del nombre `blindata` fue registrada por un tercero en PyPI
- Cambios inesperados en la cuenta de PyPI de Noesis SpA
- Cualquier código dentro de este repositorio que parezca comprometer la integridad del ecosistema

**Canal de reporte:** security@blindata.cl

Confirmamos la recepción en menos de 24 horas hábiles.

## Fuera de alcance

Este repositorio **no** protege contra:

- Compromiso de la cuenta de PyPI (mitigar con 2FA obligatorio, ya activo)
- Compromiso de la cuenta de GitHub del maintainer (mitigar con 2FA + hardware key)
- Ingeniería social contra el maintainer
- Ataques al SaaS oficial (fuera del scope de este repo — ver [blindata.cl](https://blindata.cl))

---

*Última revisión: julio 2026 · Noesis SpA*
