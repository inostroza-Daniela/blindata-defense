# Política de Seguridad — blindata-defense

Este repositorio contiene los placeholders defensivos de Noesis SpA para el ecosistema Blindata en PyPI.

## Modelo de amenazas cubierto

- **Dependency confusion attack** ([Birsan, 2021](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610))
- **Typosquatting** con variantes plausibles del nombre `blindata`
- **Namespace pollution** en el ecosistema PyPI relacionado con la marca
- **Compromiso de un workflow individual** — mitigado por aislamiento por paquete

## Arquitectura de seguridad

**Aislamiento por paquete.** Cada uno de los 9 placeholders tiene infraestructura independiente:

- Un archivo de workflow separado en `.github/workflows/publish-<slug>.yml`
- Un environment separado en GitHub (`pypi-<slug>`) con sus propios reviewers y branch protections
- Un pending publisher separado en PyPI, apuntando a su workflow y environment específicos
- Una cadena de confirmación única (`PUBLISH-<slug>`) — no se puede confundir uno con otro

Un atacante que comprometa la ejecución de un workflow solo puede publicar ese paquete. Los otros 8 permanecen protegidos.

## Publicación segura vía Trusted Publishing

- Publicación con **OIDC** entre GitHub Actions y PyPI. No hay tokens de PyPI almacenados en secretos de GitHub, en el repositorio, ni en ninguna máquina de desarrollo.
- Cada workflow requiere confirmación manual escrita con la cadena única del paquete.
- Cada job de publicación está protegido por un GitHub Environment con reviewer requerido.
- Permisos mínimos de cada workflow: `id-token: write` (solo para OIDC) y `contents: read`.
- Solo la branch `main` puede desplegar a cualquier environment de publicación.

## Rotación de credenciales

Como no se usan tokens de PyPI, no hay credenciales que rotar. La confianza entre GitHub y PyPI se basa en:

- El identificador del repositorio (`inostroza-Daniela/blindata-defense`)
- El nombre específico del workflow (`publish-<slug>.yml`)
- El environment específico de GitHub (`pypi-<slug>`)

Si alguno de estos cambia, la confianza se rompe automáticamente y hay que reconfigurarla en PyPI.

## Reporte de vulnerabilidades

Si detectas alguna de las siguientes situaciones, repórtala inmediatamente:

- Uno de los placeholders publica una versión que **no** proviene del workflow oficial correspondiente
- Una nueva variante del nombre `blindata` fue registrada por un tercero en PyPI
- Cambios inesperados en la cuenta de PyPI de Noesis SpA
- Cualquier código dentro de este repositorio que parezca comprometer la integridad del ecosistema

**Canal de reporte:** security@blindata.cl

Confirmamos la recepción en menos de 24 horas hábiles.

## Fuera de alcance

Este repositorio **no** protege contra:

- Compromiso de la cuenta de PyPI (mitigar con 2FA obligatorio, ya activo)
- Compromiso de la cuenta de GitHub del maintainer (mitigar con 2FA + hardware key recomendada)
- Ingeniería social contra el maintainer
- Ataques al SaaS oficial (fuera del scope de este repo — ver [blindata.cl](https://blindata.cl))

---

*Última revisión: julio 2026 · Noesis SpA*
