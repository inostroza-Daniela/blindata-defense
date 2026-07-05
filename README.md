# blindata-defense

Repositorio de **reservas defensivas de nombres** en PyPI para el ecosistema Blindata.

## Contexto

En 2021, Alex Birsan demostró el ataque conocido como [**dependency confusion**](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610), que afectó a Apple, Microsoft, PayPal, Netflix, Uber, Yelp, Tesla y muchas otras organizaciones.

El vector: si una empresa usa internamente paquetes con nombres que **no existen en PyPI público**, un atacante puede registrar esos nombres y lograr **ejecución remota de código** cuando pipelines de deploy los instalan por error desde el índice público.

Este repositorio publica **placeholders vacíos** en PyPI bajo los nombres que Noesis SpA reserva para su producto Blindata, cerrando ese vector de forma permanente.

## Nombres reservados

Este repositorio publica los siguientes paquetes placeholder en PyPI:

| Nombre en PyPI | Razón de la reserva |
|---|---|
| `blindata-pro` | Nombre esperado del SaaS Pro; el más crítico |
| `blindata-cl` | Variante geográfica de la marca |
| `blindata_pro` | Variante con underscore (typosquatting) |
| `blindatapro` | Variante pegada (typosquatting) |
| `blindata-community` | Confusión con el paquete Community real |
| `blindata-starter` | Nombre de plan comercial |
| `blindata-professional` | Nombre de plan comercial |
| `blindata-business` | Nombre de plan comercial |
| `blindata-enterprise` | Nombre de plan comercial |

## ¿Qué contienen los placeholders?

Cada uno contiene un único módulo Python que, al importarse, lanza `NotImplementedError` con instrucciones para llegar al paquete correcto:

```python
>>> import blindata_pro
Traceback (most recent call last):
  ...
NotImplementedError: Este nombre de paquete está reservado por Noesis SpA...
  Si buscas la librería Community (open source):
      pip install blindata
  Para acceso al SaaS oficial: https://blindata.cl
```

Los placeholders:

- **No tienen dependencias externas** (superficie de ataque mínima)
- **No exponen información** sobre la arquitectura de los productos reales
- **Están marcados como `Development Status :: 7 - Inactive`** para señalar claramente que no se desarrollan
- **Usan licencia propietaria** (no MIT) para prevenir confusión con Community

## ¿Buscas el paquete real?

- **Community (open source, gratuito):**
  ```bash
  pip install blindata
  ```
- **Documentación:** https://github.com/inostroza-Daniela/blindata
- **SaaS oficial:** https://blindata.cl

## Publicación

La publicación a PyPI se realiza vía **[Trusted Publishing (OIDC)](https://docs.pypi.org/trusted-publishers/)** desde GitHub Actions. **No se usan tokens de PyPI en ningún momento** — el token es efímero y se genera para cada ejecución del workflow.

Ver [`.github/workflows/publish.yml`](.github/workflows/publish.yml) y [`SECURITY.md`](SECURITY.md).

## Reporte de seguridad

Si detectas que uno de estos placeholders fue comprometido, publica código no autorizado, o si tienes conocimiento de una variante no cubierta que debería reservarse, reporta a: **security@blindata.cl**

Ver [`SECURITY.md`](SECURITY.md) para el procedimiento completo.

---

*Noesis SpA · Santiago, Chile · [blindata.cl](https://blindata.cl)*
