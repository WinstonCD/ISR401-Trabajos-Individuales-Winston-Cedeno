# GA-EXP-02 — Informe de coevaluación de exposiciones

**Asignatura:** Ingeniería de Requerimientos (ISR-401)  
**Actividad:** GA-EXP-02 — Informe de la coevaluación de la exposición de sus compañeros  
**Exposición observada:** GA-SUM-02 (EXP-1)  
**Evaluador:** Cedeño Avila Winston Damian  
**Equipo del evaluador:** Equipo #3 Jira y ChatGPT, CNVR  
**Fecha:** 2 de diciembre de 2026

## Estructura de entrega

```text
GA-EXP-02/
├── README.md
├── main.tex
├── main.pdf
├── referencias.bib
├── evidencias/
│   ├── README.md
│   ├── observaciones-grupo-01-APS.txt
│   ├── observaciones-grupo-02-CMR.txt
│   └── observaciones-grupo-04-GR.txt
└── informes/
    ├── grupo-01-APS.tex
    ├── grupo-02-CMR.tex
    └── grupo-04-GR.tex
```

Se incluyen los informes de los equipos #1 APS, #2 CMR y #4 GR. Se excluye al Equipo #3 porque corresponde al equipo del evaluador.

## Resultados sugeridos

| Equipo | Herramientas | Duración observada | Nota sugerida |
|---|---|---:|---:|
| #1 APS | Visual Paradigm y Figma Make | 27 min | 9,38/10 |
| #2 CMR | Claude y Taiga | 21 min | 9,38/10 |
| #4 GR | ReqView y Gemini | 37 min | 9,00/10 |

Las evaluaciones registran el dominio del tema, las explicaciones, las demostraciones y las respuestas a preguntas. También conservan los tiempos observados frente a los 30 minutos asignados. Las notas son sugeridas y no sustituyen la calificación del docente.

## Rúbrica y cálculo

Cada informe contiene identificación, los seis indicadores D1–D6 con nivel y evidencia concreta, nota sugerida y retroalimentación constructiva con un punto fuerte y un aspecto a mejorar.

Pesos aplicados: D1 = 10, D2 = 20, D3 = 15, D4 = 20, D5 = 25 y D6 = 10.

`N = (10D1 + 20D2 + 15D3 + 20D4 + 25D5 + 10D6) / 40`

## Compilación

`main.tex` es el documento principal y reúne los tres informes, separados mediante saltos de página. Para generar el PDF en Overleaf, selecciona **pdfLaTeX** como compilador.

También se puede compilar localmente con:

```bash
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Los archivos de `informes/` contienen las fuentes individuales de cada equipo y pueden compilarse por separado. `referencias.bib` se conserva como archivo bibliográfico del proyecto; no se agregan referencias que no estén identificadas en los materiales observados.

## Evidencias

La carpeta `evidencias/` contiene tres registros TXT elaborados a partir de los apuntes del evaluador, uno por cada equipo observado. No se incorporan grabaciones de audio o video, de acuerdo con las indicaciones de la actividad.

## Estado

Entrega organizada con el documento fuente, PDF consolidado, fuentes individuales y registros de observación.