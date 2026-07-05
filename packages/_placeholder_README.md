# Nombre reservado por Noesis SpA

Este paquete es un **placeholder de seguridad**. No contiene código funcional.

## ¿Por qué existe?

Este paquete fue publicado por [Noesis SpA](https://blindata.cl) como medida defensiva contra **dependency confusion attacks** — una técnica de ataque documentada por [Alex Birsan en 2021](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610) que afectó a Apple, Microsoft, PayPal, Netflix y decenas de organizaciones más.

## ¿Qué hace?

Al importarlo, lanza `NotImplementedError` inmediatamente con instrucciones para llegar al paquete correcto.

```python
>>> import blindata_pro
NotImplementedError: Este nombre de paquete está reservado por Noesis SpA...
```

## ¿Buscas la librería real?

- **Community (open source, gratuito):**
  ```bash
  pip install blindata
  ```
- **Documentación:** https://github.com/inostroza-Daniela/blindata
- **SaaS oficial y features avanzadas:** https://blindata.cl

## Reporte de seguridad

Si encuentras que este paquete fue comprometido o publica código no autorizado, reporta a: **security@blindata.cl** (o vía formulario en blindata.cl)

---

*Noesis SpA · Santiago, Chile*
