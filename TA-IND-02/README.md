# TA-IND-02 · Priorización de requisitos (MoSCoW, Kano y votación ponderada)

Ingeniería de Requerimientos (ISR-401) · Dominio 7: Taller mecánico (órdenes de trabajo y repuestos).

## Estructura

| Ruta | Contenido |
|---|---|
| `main.tex` / `main.pdf` | Informe (fuente y PDF compilado) |
| `referencias.bib` | Referencias en estilo IEEE |
| `requisitos.csv` | Los 20 requisitos con MoSCoW, esfuerzo y justificación |
| `datos/kano.csv` | Respuestas Kano (exportadas del formulario) |
| `datos/votacion.csv` | Votaciones de 100 puntos (exportadas del formulario) |
| `datos/resultados_*.csv` | Salidas del script de cálculo |
| `scripts/calcular.py` | Cálculo de Kano, votación y Spearman |
| `scripts/crear_formularios.gs` | Google Apps Script que crea los dos formularios |
| `formularios/` | Texto de los instrumentos aplicados |
| `evidencias/MANIFIESTO.md` | Registro de participantes sin datos personales |

## Compilar el PDF

Requisitos: TeX Live (o MiKTeX) con `IEEEtran`, `babel` (español), `biblatex` con el backend `biber`, `csquotes`, `lmodern`, `microtype`, `longtable`, `tabularx`, `booktabs`, `enumitem`, `needspace`, `xcolor`, `geometry` e `hyperref`.

```bash
cd TA-IND-02
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

El archivo principal es `main.tex` y las referencias están en `referencias.bib`. El orden es obligatorio: `biber` genera la bibliografía y las dos pasadas finales resuelven las referencias cruzadas.

## Reproducir los cálculos

Requisitos: Python 3.8 o superior, sin librerías externas.

```bash
cd TA-IND-02
python3 scripts/calcular.py
```

Lee `requisitos.csv`, `datos/kano.csv` y `datos/votacion.csv`, y escribe `datos/resultados_kano.csv`, `datos/resultados_votacion.csv` y `datos/resultados_spearman.csv`.
